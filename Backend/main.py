"""
WheelTrack AIIMS — FastAPI Backend
AI-Powered Hospital Wheelchair Management System
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import json

from Backend.routes import wheelchairs, requests, staff, housekeeping, emergency, analytics, audit, websocket
from Backend.ws_manager import manager
from Backend.database import SessionLocal
from Backend.models import Wheelchair

app = FastAPI(
    title="WheelTrack AIIMS",
    description="AI-Powered Hospital Wheelchair Management System — AIIMS Delhi",
    version="0.1.0",
)

# Allow frontend dev server to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(wheelchairs.router)
app.include_router(wheelchairs.beacon_router)
app.include_router(requests.router)
app.include_router(staff.router)
app.include_router(housekeeping.router)
app.include_router(emergency.router)
app.include_router(analytics.router)
app.include_router(audit.router)
app.include_router(websocket.router)

async def broadcast_wheelchairs():
    """Background task to push live positions to all connected WebSocket clients every 3 seconds."""
    while True:
        await asyncio.sleep(3)
        if not manager.active_connections:
            continue
            
        db = SessionLocal()
        try:
            wcs = db.query(Wheelchair).all()
            data = {
                "type": "POSITIONS_UPDATE",
                "emergency": emergency.emergency_state.is_active,
                "target_zone": emergency.emergency_state.target_zone.value if emergency.emergency_state.target_zone else None,
                "data": [{
                    "wheelchair_id": wc.wheelchair_id,
                    "zone": wc.zone.value if wc.zone else None,
                    "status": wc.status.value if wc.status else None,
                    "rssi": wc.rssi
                } for wc in wcs]
            }
            await manager.broadcast(json.dumps(data))
        except Exception as e:
            print(f"Broadcast error: {e}")
        finally:
            db.close()

from Backend.ai.demand_forecast import initialize_models
from Backend.ai.anomaly_detection import train_anomaly_model, sweep_anomalies
from Backend.ai.predictive_maintenance import train_maintenance_model, sweep_maintenance

async def anomaly_sweep_task():
    """Background task to run IsolationForest sweeps constantly looking for lost wheelchairs."""
    while True:
        await asyncio.sleep(20)  # Sweep every 20s
        db = SessionLocal()
        try:
            sweep_anomalies(db)
        except Exception as e:
            print(f"Anomaly sweep error: {e}")
        finally:
            db.close()

async def maintenance_sweep_task():
    """Background task running LogisticRegression to predict fleet degradations."""
    while True:
        await asyncio.sleep(30)  # Sweep every 30s
        db = SessionLocal()
        try:
            sweep_maintenance(db)
        except Exception as e:
            print(f"Maintenance sweep error: {e}")
        finally:
            db.close()

@app.on_event("startup")
async def startup_event():
    # Initialize ML models in the background
    asyncio.create_task(asyncio.to_thread(initialize_models))
    asyncio.create_task(asyncio.to_thread(train_anomaly_model))
    asyncio.create_task(asyncio.to_thread(train_maintenance_model))
    
    # Start WebSocket broadcaster
    asyncio.create_task(broadcast_wheelchairs())
    # Start ML sweeping task
    asyncio.create_task(anomaly_sweep_task())
    asyncio.create_task(maintenance_sweep_task())

@app.get("/")
async def root():
    return {
        "service": "WheelTrack AIIMS",
        "status": "running",
        "version": "0.1.0",
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}
