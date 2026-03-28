from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timezone

from Backend.database import get_db
from Backend.models import Wheelchair, AuditLog, Request, RequestStatus, WheelchairStatus
from Backend.schemas import StaffMoveInstruction, StaffAssign

router = APIRouter(prefix="/staff", tags=["staff"])

@router.post("/move-instruction")
def move_instruction(data: StaffMoveInstruction, db: Session = Depends(get_db)):
    wc = db.query(Wheelchair).filter(Wheelchair.wheelchair_id == data.wheelchair_id).first()
    if not wc:
        raise HTTPException(status_code=404, detail="Wheelchair not found")
        
    wc.zone = data.to_zone
    
    audit = AuditLog(
        wheelchair_id=wc.wheelchair_id,
        action="STAFF_MOVE",
        details=f"Staff {data.staff_id} moved WC from {data.from_zone} to {data.to_zone}",
        staff_id=data.staff_id
    )
    db.add(audit)
    db.commit()
    return {"status": "moved"}

@router.post("/assign")
def assign_wheelchair(data: StaffAssign, db: Session = Depends(get_db)):
    req = db.query(Request).filter(Request.id == data.request_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Request not found")
        
    wc = db.query(Wheelchair).filter(Wheelchair.wheelchair_id == data.wheelchair_id).first()
    if not wc:
        raise HTTPException(status_code=404, detail="Wheelchair not found")
        
    req.status = RequestStatus.ASSIGNED
    req.assigned_wheelchair_id = wc.wheelchair_id
    
    wc.status = WheelchairStatus.IN_USE
    
    audit = AuditLog(
        wheelchair_id=wc.wheelchair_id,
        action="STAFF_ASSIGN",
        details=f"Staff {data.staff_id} assigned WC to request {req.id} in {req.zone}",
        staff_id=data.staff_id
    )
    db.add(audit)
    db.commit()
    return {"status": "assigned"}
