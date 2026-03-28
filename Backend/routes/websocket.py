from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from sqlalchemy.orm import Session
import json

from Backend.ws_manager import manager
from Backend.database import get_db
from Backend.models import Wheelchair

router = APIRouter(tags=["websocket"])

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket, db: Session = Depends(get_db)):
    await manager.connect(websocket)
    
    # Send initial data dump on connect
    wcs = db.query(Wheelchair).all()
    initial_data = {
        "type": "INITIAL_SYNC",
        "data": [{
            "wheelchair_id": wc.wheelchair_id,
            "zone": wc.zone.value if wc.zone else None,
            "status": wc.status.value if wc.status else None,
            "rssi": wc.rssi
        } for wc in wcs]
    }
    await websocket.send_text(json.dumps(initial_data))
    
    try:
        while True:
            # We can receive commands mapped from UI here in the future
            data = await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)
