---
phase: 1
plan: 1
wave: 1
---

# Plan 1.1: Project Setup and BLE Simulator

## Objective
Set up the mono-repo with FastAPI + React/Vite, and create the baseline BLE beacon simulator script.

## Context
- .gsd/SPEC.md
- .gsd/ROADMAP.md

## Tasks

<task type="auto">
  <name>Initialize Backend and Frontend Applications</name>
  <files>
    backend/main.py
    backend/requirements.txt
    frontend/package.json
  </files>
  <action>
    - Create a directory `backend/` and initialize a basic FastAPI app in `main.py`
    - Make a requirements.txt with fastapi, uvicorn
    - Create a directory `frontend/` and initialize a Vite-React app
  </action>
  <verify>uvicorn backend.main:app & and npm run dev</verify>
  <done>Backend reachable on 8000 and frontend starting without errors</done>
</task>

<task type="auto">
  <name>BLE Simulator Script</name>
  <files>
    simulator/ble_simulator.py
  </files>
  <action>
    - Create a Python script using threading that outputs fake beacon data (wheelchair ID, zone, RSSI, status) to the terminal periodically (concept test, not yet posting to endpoint).
  </action>
  <verify>python simulator/ble_simulator.py</verify>
  <done>Script prints mock data and exits successfully if interrupted.</done>
</task>

## Success Criteria
- [ ] Backend repo set up and start-able
- [ ] Frontend React/Vite boilerplate ready
- [ ] Python simulator module running with dummy output
