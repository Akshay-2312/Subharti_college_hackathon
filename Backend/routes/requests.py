from typing import List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime, timezone

from Backend.database import get_db
from Backend.models import Request, Wheelchair, AuditLog, ZoneID, RequestPriority, WheelchairStatus, RequestStatus
from Backend.schemas import PatientRequest, RequestOut, compute_vulnerability

router = APIRouter(prefix="/requests", tags=["requests"])

def map_score_to_priority(score: float) -> RequestPriority:
    if score >= 5.0:
        return RequestPriority.CRITICAL
    elif score >= 3.0:
        return RequestPriority.HIGH
    elif score >= 1.0:
        return RequestPriority.MEDIUM
    return RequestPriority.LOW

@router.post("/", response_model=RequestOut)
def create_request(data: PatientRequest, db: Session = Depends(get_db)):
    score = compute_vulnerability(data.age_group, data.condition, data.alone)
    priority = map_score_to_priority(score)
    
    req = Request(
        patient_name=data.patient_name,
        zone=data.zone,
        vulnerability_score=score,
        priority=priority,
        language=data.language,
        status=RequestStatus.PENDING
    )
    db.add(req)
    
    # Try auto-assign
    available_wc = db.query(Wheelchair).filter(
        Wheelchair.zone == data.zone,
        Wheelchair.status == WheelchairStatus.AVAILABLE
    ).first()
    
    if available_wc:
        req.status = RequestStatus.ASSIGNED
        req.assigned_wheelchair_id = available_wc.wheelchair_id
        available_wc.status = WheelchairStatus.IN_USE
        
        audit = AuditLog(
            wheelchair_id=available_wc.wheelchair_id,
            action="AUTO_ASSIGN_REQUEST",
            details=f"Assigned to {data.zone} request. Priority: {priority.value}"
        )
        db.add(audit)
        
    db.commit()
    db.refresh(req)
    return req

@router.get("/", response_model=List[RequestOut])
def list_requests(status: Optional[RequestStatus] = None, db: Session = Depends(get_db)):
    query = db.query(Request)
    if status:
        query = query.filter(Request.status == status)
    
    return query.order_by(RequestPriority.desc()).all()
