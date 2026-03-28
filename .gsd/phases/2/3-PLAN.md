---
phase: 2
plan: 3
wave: 2
---

# Plan 2.3: WebSocket Live Push

## Objective
Add a WebSocket endpoint that pushes live wheelchair positions and alert events to all connected frontends every 3 seconds.

## Context
- .gsd/SPEC.md
- Backend/main.py
- Backend/models.py
- Backend/database.py

## Tasks

<task type="auto">
  <name>WebSocket Endpoint + Connection Manager</name>
  <files>
    Backend/ws_manager.py
    Backend/routes/websocket.py
    Backend/main.py
  </files>
  <action>
    - Create ConnectionManager class in ws_manager.py:
      - Maintains set of active WebSocket connections
      - broadcast(data) — sends JSON to all connected clients
      - connect(websocket) / disconnect(websocket)
    - Create WebSocket route at /ws in routes/websocket.py:
      - On connect, immediately send full wheelchair snapshot
      - Accept incoming messages (for future use: staff commands)
    - Create a background task (asyncio) in main.py startup event:
      - Every 3 seconds, query all wheelchairs from DB
      - Broadcast {type: "positions", wheelchairs: [...]} to all connected clients
      - If emergency is active, include {type: "alert", zone: ..., message: ...}
    - Wire route into main.py
  </action>
  <verify>Connect to ws://127.0.0.1:8000/ws with a WebSocket client, verify data arrives every 3 seconds</verify>
  <done>WebSocket pushes live data to connected clients. Multiple clients can connect simultaneously.</done>
</task>

<task type="auto">
  <name>Integrate Simulator with Backend</name>
  <files>
    simulator/ble_simulator.py
  </files>
  <action>
    - Update ble_simulator.py to POST beacon data to http://127.0.0.1:8000/beacon/update instead of just printing
    - Keep console output as secondary logging
    - Add --dry-run flag to keep old print-only behavior
    - Handle connection errors gracefully (backend may not be running)
  </action>
  <verify>Start backend, start simulator, verify wheelchair positions change in DB via GET /wheelchairs</verify>
  <done>Simulator feeds live data into backend. WebSocket clients see positions update.</done>
</task>

## Success Criteria
- [x] WebSocket at /ws pushes data every 3 seconds
- [x] Multiple clients can connect simultaneously
- [x] Simulator POSTs to backend instead of just printing
- [x] Full loop: simulator → backend → WebSocket → client works
