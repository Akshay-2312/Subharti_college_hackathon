"""
WheelTrack AIIMS — Database Seeder
Seeds 450 wheelchairs across 7 AIIMS campus zones with realistic data.
"""

import random
import sys
import os

# Allow running from project root: python Backend/seed_db.py
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from Backend.database import engine, SessionLocal, Base
from Backend.models import Wheelchair, WheelchairStatus, ZoneID

# ── Zone distribution (matches master plan) ──────────────────────────────────
ZONE_DISTRIBUTION = [
    (ZoneID.RAK_OPD,       120),
    (ZoneID.MAIN_HOSPITAL, 100),
    (ZoneID.JPNA_TRAUMA,    60),
    (ZoneID.BRAIRCH,        50),
    (ZoneID.CN_CENTRE,      50),
    (ZoneID.MOTHER_CHILD,   40),
    (ZoneID.RP_EYE,         30),
]

STATUS_CHOICES = list(WheelchairStatus)
STATUS_WEIGHTS = [0.45, 0.30, 0.10, 0.07, 0.05, 0.03]


def seed():
    # Create all tables
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    # Check if already seeded
    existing = db.query(Wheelchair).count()
    if existing > 0:
        print(f"[SEED] Database already has {existing} wheelchairs. Skipping.")
        db.close()
        return

    wheelchairs = []
    wc_num = 1

    for zone, count in ZONE_DISTRIBUTION:
        for _ in range(count):
            wc = Wheelchair(
                wheelchair_id=f"WC-{wc_num:03d}",
                zone=zone,
                status=random.choices(STATUS_CHOICES, weights=STATUS_WEIGHTS, k=1)[0],
                rssi=random.randint(-90, -30),
                usage_count=random.randint(0, 500),
                age_months=random.randint(1, 36),
            )
            wheelchairs.append(wc)
            wc_num += 1

    db.bulk_save_objects(wheelchairs)
    db.commit()

    # Verify
    total = db.query(Wheelchair).count()
    db.close()

    print(f"[SEED] ✅ Seeded {total} wheelchairs across {len(ZONE_DISTRIBUTION)} zones")

    # Print breakdown
    db = SessionLocal()
    for zone, expected in ZONE_DISTRIBUTION:
        actual = db.query(Wheelchair).filter(Wheelchair.zone == zone).count()
        print(f"  • {zone.value:20s}  →  {actual:3d} wheelchairs (expected {expected})")
    db.close()


if __name__ == "__main__":
    seed()
