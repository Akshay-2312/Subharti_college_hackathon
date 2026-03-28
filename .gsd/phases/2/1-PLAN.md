---
phase: 2
plan: 1
wave: 1
---

# Plan 2.1: Core CRUD Endpoints — Wheelchairs, Beacons & Requests

## Objective
Build the foundational REST endpoints that let the simulator feed data in and let frontends read wheelchair state. Also handle patient wheelchair requests with vulnerability scoring.

## Context
- .gsd/SPEC.md
- Backend/main.py
- Backend/models.py
- Backend/database.py

## Tasks

<task type="auto">
  <name>Pydantic Schemas</name>
  <files>
    Backend/schemas.py
  </files>
  <action>
    - Create Pydantic request/response models for all endpoints:
      - BeaconUpdate (wheelchair_id, zone, rssi, status, timestamp)
      - WheelchairOut (all fields from Wheelchair model)
      - PatientRequest (zone, vulnerability fields: age_group, condition, alone, language)
      - RequestOut (id, zone, vulnerability_score, priority, status, assigned_wheelchair_id)
    - Include vulnerability score computation helper: Senior=3, Post-surgery/Disabled=2, Alone=2, child bonus=1
  </action>
  <verify>python -c "from Backend.schemas import BeaconUpdate, WheelchairOut, PatientRequest"</verify>
  <done>All schema classes importable without error.</done>
</task>

<task type="auto">
  <name>Beacon + Wheelchair + Request Endpoints</name>
  <files>
    Backend/routes/wheelchairs.py
    Backend/routes/requests.py
    Backend/main.py
  </files>
  <action>
    - POST /beacon/update — receive simulator beacon data, update wheelchair position/status/rssi in DB, log to location_log, write audit_log entry
    - GET /wheelchairs — return all 450 wheelchair positions with status, zone, rssi. Support ?zone= and ?status= query filters
    - GET /wheelchairs/{wheelchair_id} — single wheelchair detail
    - POST /request — patient submits request with vulnerability form (age_group, condition, alone). Compute vulnerability_score, assign priority, find nearest AVAILABLE wheelchair in same zone, auto-assign if available. Log to audit_log
    - GET /requests — list all requests with ?status= filter
    - Wire routes into main.py via APIRouter
  </action>
  <verify>Start server, POST a beacon update via curl, GET /wheelchairs, POST a request</verify>
  <done>All 5 endpoints return correct JSON. Beacon updates persist. Request auto-assigns wheelchair.</done>
</task>

## Success Criteria
- [x] Schemas importable
- [x] POST /beacon/update persists data
- [x] GET /wheelchairs returns 450 records (with filters)
- [x] POST /request computes vulnerability score and auto-assigns
