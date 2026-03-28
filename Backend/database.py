"""
WheelTrack AIIMS — Database Connection Setup
SQLite database engine and session management.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Store DB file in project root
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "wheeltrack.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # needed for FastAPI async
    echo=False,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    """FastAPI dependency — yields a DB session and closes it after use."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Create all tables. Import models before calling this."""
    from Backend import models  # noqa: F401 — ensures tables are registered
    Base.metadata.create_all(bind=engine)
    print(f"[DB] Tables created at {DB_PATH}")
