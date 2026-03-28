---
phase: 2
plan: 2
wave: 1
---

# Plan 2.2: Staff, Housekeeping, Emergency & Audit Endpoints

## Objective
Build the operational endpoints used by staff (move confirmation, emergency override), housekeeping (cleaning workflow), and admin (analytics, audit trail).

## Context
- .gsd/SPEC.md
- Backend/main.py
- Backend/models.py
- Backend/schemas.py (from Plan 2.1)

## Tasks

<task type="auto">
  <name>Staff + Housekeeping + Emergency Endpoints</name>
  <files>
    Backend/routes/staff.py
    Backend/routes/housekeeping.py
    Backend/routes/emergency.py
  </files>
  <action>
    - POST /staff/move-instruction — staff confirms wheelchair redistribution done (wheelchair_id, from_zone, to_zone). Update wheelchair zone in DB, log to audit_log
    - POST /staff/assign — staff manually assigns wheelchair to a pending request
    - POST /housekeeping/clean — mark wheelchair cleaned. Update status NEEDS_CLEANING → AVAILABLE, set last_cleaned timestamp, remove from cleaning_queue, write audit_log
    - GET /housekeeping/queue — list all wheelchairs pending cleaning with location
    - POST /emergency — Code Red trigger. Takes target_zone. Sets all AVAILABLE wheelchairs in surrounding zones to redirect toward target. Creates audit_log entries. Returns count of wheelchairs redirected
    - POST /emergency/cancel — cancel Code Red, restore normal mode
    - Wire all routes into main.py
  </action>
  <verify>curl POST /housekeeping/clean, POST /emergency with a zone, verify audit_log entries</verify>
  <done>All staff/housekeeping/emergency endpoints work. Code Red moves wheelchairs to target zone.</done>
</task>

<task type="auto">
  <name>Analytics + Audit Endpoints</name>
  <files>
    Backend/routes/analytics.py
    Backend/routes/audit.py
  </files>
  <action>
    - GET /analytics — return JSON with: wheelchair count per zone, count per status, fleet health breakdown (active/damaged/condemned), peak hour data
    - GET /audit — full append-only audit log. Support query params: ?wheelchair_id=, ?start_date=, ?end_date=, ?limit=
    - GET /audit/export — placeholder that returns audit data (PDF export in later phase)
    - Wire into main.py
  </action>
  <verify>GET /analytics returns valid breakdown, GET /audit returns log entries</verify>
  <done>Analytics shows accurate fleet stats. Audit log is filterable and append-only.</done>
</task>

## Success Criteria
- [x] POST /staff/move-instruction updates zones
- [x] POST /housekeeping/clean transitions wheelchair to AVAILABLE
- [x] POST /emergency redirects wheelchairs to target zone
- [x] GET /analytics returns fleet health breakdown
- [x] GET /audit returns filterable log
