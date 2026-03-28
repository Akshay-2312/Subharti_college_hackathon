---
phase: 1
plan: 2
wave: 1
---

# Plan 1.2: Database Schema & Seeding

## Objective
Establish the foundational SQLite database tables and seed it with 450 simulated wheelchairs across the 7 AIIMS campus zones.

## Context
- .gsd/SPEC.md
- .gsd/ROADMAP.md

## Tasks

<task type="auto">
  <name>Database Models and Schema Initialization</name>
  <files>
    backend/database.py
    backend/models.py
  </files>
  <action>
    - Define SQLite ORM tables for: wheelchairs, requests, location_log, audit_log, qr_scans, cleaning_queue.
    - Set up the SQLite connection setup in `backend/database.py`.
    - Ensure all lifecycle states are covered in the wheelchair model.
  </action>
  <verify>python -c "import backend.database"</verify>
  <done>Models initialize and database gets created successfully.</done>
</task>

<task type="auto">
  <name>Seed Wheelchair Data</name>
  <files>
    backend/seed_db.py
  </files>
  <action>
    - Create a seed script that loads 450 wheelchairs.
    - Setup distribution: 120 in RAK OPD, 100 in Main Hospital, 60 in JPNA Trauma, etc.
    - Assign realistic simulated usage counters.
  </action>
  <verify>python backend/seed_db.py</verify>
  <done>Database correctly initialized with exactly 450 wheelchair records and valid zones.</done>
</task>

## Success Criteria
- [ ] SQLite database is structured
- [ ] 450 Wheelchairs seeded with accurate locations
