"""
WheelTrack AIIMS — Pydantic models for API
"""
from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime
from Backend.models import ZoneID, WheelchairStatus, RequestPriority, RequestStatus, CleaningStatus

class BeaconUpdate(BaseModel):
    wheelchair_id: str
    zone: ZoneID
    rssi: int
    status: WheelchairStatus
    timestamp: float

class WheelchairOut(BaseModel):
    id: int
    wheelchair_id: str
    zone: ZoneID
    status: WheelchairStatus
    rssi: int
    usage_count: int
    age_months: int
    last_cleaned: datetime
    last_maintained: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class PatientRequest(BaseModel):
    patient_name: Optional[str] = "Anonymous"
    zone: ZoneID
    age_group: str = "adult"  # child, adult, senior
    condition: str = "general" # general, disabled, post-surgery
    alone: bool = False
    language: str = "en"

class RequestOut(BaseModel):
    id: int
    patient_name: Optional[str]
    zone: ZoneID
    vulnerability_score: float
    priority: RequestPriority
    status: RequestStatus
    assigned_wheelchair_id: Optional[str]
    language: str
    created_at: datetime
    resolved_at: Optional[datetime]

    class Config:
        from_attributes = True
        
def compute_vulnerability(age_group: str, condition: str, alone: bool) -> float:
    score = 0.0
    if age_group == "senior":
        score += 3.0
    elif age_group == "child":
        score += 1.0
        
    if condition == "post-surgery" or condition == "disabled":
        score += 2.0
        
    if alone:
        score += 2.0
        
    return score

class StaffMoveInstruction(BaseModel):
    wheelchair_id: str
    from_zone: ZoneID
    to_zone: ZoneID
    staff_id: str

class StaffAssign(BaseModel):
    request_id: int
    wheelchair_id: str
    staff_id: str

class HousekeepingClean(BaseModel):
    wheelchair_id: str
    staff_id: str

class EmergencyTrigger(BaseModel):
    target_zone: ZoneID
    staff_id: str
