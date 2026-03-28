"""
WheelTrack AIIMS — SQLAlchemy Models
Covers all 6 tables: wheelchairs, requests, location_log, audit_log, qr_scans, cleaning_queue.
"""

import enum
from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Enum,
    Text,
    Boolean,
    ForeignKey,
)

from Backend.database import Base


# ── Enums ────────────────────────────────────────────────────────────────────

class WheelchairStatus(str, enum.Enum):
    AVAILABLE = "AVAILABLE"
    IN_USE = "IN_USE"
    NEEDS_CLEANING = "NEEDS_CLEANING"
    IDLE_LOST = "IDLE_LOST"
    MAINTENANCE = "MAINTENANCE"
    CONDEMNED = "CONDEMNED"


class ZoneID(str, enum.Enum):
    RAK_OPD = "RAK_OPD"
    MAIN_HOSPITAL = "MAIN_HOSPITAL"
    JPNA_TRAUMA = "JPNA_TRAUMA"
    BRAIRCH = "BRAIRCH"
    CN_CENTRE = "CN_CENTRE"
    MOTHER_CHILD = "MOTHER_CHILD"
    RP_EYE = "RP_EYE"


class RequestPriority(str, enum.Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class RequestStatus(str, enum.Enum):
    PENDING = "PENDING"
    ASSIGNED = "ASSIGNED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class CleaningStatus(str, enum.Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"


def _utcnow():
    return datetime.now(timezone.utc)


# ── Tables ───────────────────────────────────────────────────────────────────

class Wheelchair(Base):
    __tablename__ = "wheelchairs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    wheelchair_id = Column(String(10), unique=True, nullable=False, index=True)  # WC-001
    zone = Column(Enum(ZoneID), nullable=False)
    status = Column(Enum(WheelchairStatus), default=WheelchairStatus.AVAILABLE, nullable=False)
    rssi = Column(Integer, default=-60)
    usage_count = Column(Integer, default=0)
    age_months = Column(Integer, default=0)
    last_cleaned = Column(DateTime, default=_utcnow)
    last_maintained = Column(DateTime, default=_utcnow)
    created_at = Column(DateTime, default=_utcnow)
    updated_at = Column(DateTime, default=_utcnow, onupdate=_utcnow)


class Request(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_name = Column(String(100), nullable=True)
    zone = Column(Enum(ZoneID), nullable=False)
    vulnerability_score = Column(Float, default=0.0)
    priority = Column(Enum(RequestPriority), default=RequestPriority.MEDIUM)
    status = Column(Enum(RequestStatus), default=RequestStatus.PENDING)
    assigned_wheelchair_id = Column(String(10), ForeignKey("wheelchairs.wheelchair_id"), nullable=True)
    language = Column(String(5), default="en")  # en / hi
    created_at = Column(DateTime, default=_utcnow)
    resolved_at = Column(DateTime, nullable=True)


class LocationLog(Base):
    __tablename__ = "location_log"

    id = Column(Integer, primary_key=True, autoincrement=True)
    wheelchair_id = Column(String(10), ForeignKey("wheelchairs.wheelchair_id"), nullable=False, index=True)
    zone = Column(Enum(ZoneID), nullable=False)
    rssi = Column(Integer)
    status = Column(Enum(WheelchairStatus))
    timestamp = Column(DateTime, default=_utcnow)


class AuditLog(Base):
    __tablename__ = "audit_log"

    id = Column(Integer, primary_key=True, autoincrement=True)
    wheelchair_id = Column(String(10), ForeignKey("wheelchairs.wheelchair_id"), nullable=True)
    action = Column(String(100), nullable=False)
    details = Column(Text, nullable=True)
    staff_id = Column(String(50), nullable=True)
    timestamp = Column(DateTime, default=_utcnow)


class QRScan(Base):
    __tablename__ = "qr_scans"

    id = Column(Integer, primary_key=True, autoincrement=True)
    zone = Column(Enum(ZoneID), nullable=False)
    scan_type = Column(String(20), default="patient")  # patient / staff
    vulnerability_score = Column(Float, default=0.0)
    language = Column(String(5), default="en")
    timestamp = Column(DateTime, default=_utcnow)


class CleaningQueue(Base):
    __tablename__ = "cleaning_queue"

    id = Column(Integer, primary_key=True, autoincrement=True)
    wheelchair_id = Column(String(10), ForeignKey("wheelchairs.wheelchair_id"), nullable=False)
    zone = Column(Enum(ZoneID), nullable=False)
    status = Column(Enum(CleaningStatus), default=CleaningStatus.PENDING)
    assigned_to = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=_utcnow)
    completed_at = Column(DateTime, nullable=True)
