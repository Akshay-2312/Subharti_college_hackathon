from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timezone

from Backend.database import get_db
from Backend.models import Wheelchair, LocationLog, AuditLog, ZoneID, WheelchairStatus
from Backend.schemas import WheelchairOut, BeaconUpdate

router = APIRouter(prefix="/wheelchairs", tags=["wheelchairs"])

@router.get("/", response_model=List[WheelchairOut])
def get_wheelchairs(zone: Optional[ZoneID] = None, status: Optional[WheelchairStatus] = None, db: Session = Depends(get_db)):
    query = db.query(Wheelchair)
    if zone:
        query = query.filter(Wheelchair.zone == zone)
    if status:
        query = query.filter(Wheelchair.status == status)
    return query.all()

@router.get("/{wheelchair_id}", response_model=WheelchairOut)
def get_wheelchair(wheelchair_id: str, db: Session = Depends(get_db)):
    wc = db.query(Wheelchair).filter(Wheelchair.wheelchair_id == wheelchair_id).first()
    if not wc:
        raise HTTPException(status_code=404, detail="Wheelchair not found")
    return wc

beacon_router = APIRouter(prefix="/beacon", tags=["beacon"])

@beacon_router.post("/update")
def update_beacon(data: BeaconUpdate, db: Session = Depends(get_db)):
    wc = db.query(Wheelchair).filter(Wheelchair.wheelchair_id == data.wheelchair_id).first()
    if not wc:
        raise HTTPException(status_code=404, detail="Wheelchair not found. Run seeder.")
    
    # Check if zone or status changed for auditing
    if wc.zone != data.zone or wc.status != data.status:
        audit = AuditLog(
            wheelchair_id=wc.wheelchair_id,
            action="BEACON_UPDATE",
            details=f"Zone {wc.zone}->{data.zone}, Status {wc.status}->{data.status}"
        )
        db.add(audit)
        
    wc.zone = data.zone
    wc.rssi = data.rssi
    wc.status = data.status
    wc.updated_at = datetime.fromtimestamp(data.timestamp, tz=timezone.utc)
    
    loc_log = LocationLog(
        wheelchair_id=wc.wheelchair_id,
        zone=data.zone,
        rssi=data.rssi,
        status=data.status,
        timestamp=wc.updated_at
    )
    db.add(loc_log)
    db.commit()
    return {"status": "ok"}
