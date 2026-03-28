from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional

from Backend.database import get_db
from Backend.models import Wheelchair, AuditLog, ZoneID, WheelchairStatus
from Backend.schemas import EmergencyTrigger

router = APIRouter(prefix="/emergency", tags=["emergency"])

class EmergencyState:
    is_active: bool = False
    target_zone: Optional[ZoneID] = None

# Global state for prototype
emergency_state = EmergencyState()

@router.post("/")
def trigger_emergency(data: EmergencyTrigger, db: Session = Depends(get_db)):
    emergency_state.is_active = True
    emergency_state.target_zone = data.target_zone
    
    # In real app: find wheelchairs in surrounding zones that are AVAILABLE
    # For now, just re-assign 20% of AVAILABLE wheelchairs on campus to this zone
    available = db.query(Wheelchair).filter(
        Wheelchair.status == WheelchairStatus.AVAILABLE,
        Wheelchair.zone != data.target_zone
    ).limit(10).all()
    
    count = 0
    for wc in available:
        # Move them logically toward the target zone (Code Red redirect)
        old_zone = wc.zone
        wc.zone = data.target_zone
        audit = AuditLog(
            wheelchair_id=wc.wheelchair_id,
            action="CODE_RED_REDIRECT",
            details=f"Redirected from {old_zone} to {data.target_zone} due to emergency",
            staff_id=data.staff_id
        )
        db.add(audit)
        count += 1
        
    db.commit()
    return {"status": "code_red_active", "wheelchairs_redirected": count, "target": data.target_zone}

@router.post("/cancel")
def cancel_emergency():
    emergency_state.is_active = False
    emergency_state.target_zone = None
    return {"status": "code_red_cancelled"}

@router.get("/status")
def get_emergency_status():
    return {
        "is_active": emergency_state.is_active,
        "target_zone": emergency_state.target_zone
    }
