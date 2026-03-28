from typing import Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from Backend.database import get_db
from Backend.models import AuditLog

router = APIRouter(prefix="/audit", tags=["audit"])

@router.get("/")
def get_audit(wheelchair_id: Optional[str] = None, limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(AuditLog)
    if wheelchair_id:
        query = query.filter(AuditLog.wheelchair_id == wheelchair_id)
        
    return query.order_by(AuditLog.timestamp.desc()).limit(limit).all()

@router.get("/export")
def export_audit(db: Session = Depends(get_db)):
    # Placeholder for PDF generation
    return {
        "status": "success",
        "file": "audit_export.pdf",
        "log_count": db.query(AuditLog).count()
    }
