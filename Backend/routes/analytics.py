from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from Backend.database import get_db
from Backend.models import Wheelchair, WheelchairStatus, ZoneID

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/")
def get_analytics(db: Session = Depends(get_db)):
    # Group by Zone
    zone_counts = db.query(Wheelchair.zone, func.count(Wheelchair.id)).group_by(Wheelchair.zone).all()
    
    # Group by Status
    status_counts = db.query(Wheelchair.status, func.count(Wheelchair.id)).group_by(Wheelchair.status).all()
    
    total = sum([c[1] for c in zone_counts])
    
    active = sum([c[1] for c in status_counts if c[0] in (WheelchairStatus.AVAILABLE, WheelchairStatus.IN_USE)])
    damaged = sum([c[1] for c in status_counts if c[0] == WheelchairStatus.MAINTENANCE])
    condemned = sum([c[1] for c in status_counts if c[0] == WheelchairStatus.CONDEMNED])
    lost = sum([c[1] for c in status_counts if c[0] == WheelchairStatus.IDLE_LOST])

    return {
        "total": total,
        "by_zone": {z.value: c for z, c in zone_counts},
        "by_status": {s.value: c for s, c in status_counts},
        "health": {
            "active": active,
            "damaged": damaged,
            "lost": lost,
            "condemned": condemned
        }
    }

from Backend.ai.demand_forecast import predict_demand

@router.get("/demand-forecast")
def get_demand_forecast(zone: ZoneID, hours: int = 12):
    return predict_demand(zone, hours)
