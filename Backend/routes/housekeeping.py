from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timezone

from Backend.database import get_db
from Backend.models import Wheelchair, AuditLog, WheelchairStatus, CleaningQueue, CleaningStatus
from Backend.schemas import HousekeepingClean

router = APIRouter(prefix="/housekeeping", tags=["housekeeping"])

@router.post("/clean")
def mark_cleaned(data: HousekeepingClean, db: Session = Depends(get_db)):
    wc = db.query(Wheelchair).filter(Wheelchair.wheelchair_id == data.wheelchair_id).first()
    if not wc:
        raise HTTPException(status_code=404, detail="Wheelchair not found")
        
    wc.status = WheelchairStatus.AVAILABLE
    wc.last_cleaned = datetime.now(timezone.utc)
    
    # Update cleaning queue if it was there
    tasks = db.query(CleaningQueue).filter(
        CleaningQueue.wheelchair_id == wc.wheelchair_id,
        CleaningQueue.status != CleaningStatus.DONE
    ).all()
    
    for task in tasks:
        task.status = CleaningStatus.DONE
        task.completed_at = wc.last_cleaned
        
    audit = AuditLog(
        wheelchair_id=wc.wheelchair_id,
        action="CLEANED",
        details="Wheelchair cleaned and returned to AVAILABLE",
        staff_id=data.staff_id
    )
    db.add(audit)
    db.commit()
    return {"status": "cleaned"}
    
@router.get("/queue")
def get_cleaning_queue(db: Session = Depends(get_db)):
    # Returns wheelchairs that are currently marked NEEDS_CLEANING
    # This also acts as the implicit queue based on state
    wcs = db.query(Wheelchair).filter(Wheelchair.status == WheelchairStatus.NEEDS_CLEANING).all()
    return wcs
