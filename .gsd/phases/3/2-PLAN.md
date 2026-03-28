---
phase: 3
plan: 2
wave: 1
---

# Plan 3.2: Anomaly Detection (Isolation Forest)

## Objective
Train an Isolation Forest model on historical beacon telemetry to actively flag non-moving wheelchairs in non-designated areas as `IDLE_LOST`.

## Context
- `Backend/ai/anomaly_detection.py`
- `Backend/routes/wheelchairs.py` (beacon update hook)

## Tasks

<task type="auto">
  <name>Isolation Forest Logic</name>
  <files>
    Backend/ai/anomaly_detection.py
    Backend/routes/wheelchairs.py
  </files>
  <action>
    - Create `Backend/ai/anomaly_detection.py`.
    - Define a `scikit-learn` `IsolationForest` that trains on synthetic location logs mapping dwell times per zone.
    - Hook the detection logic into the `POST /beacon/update` route (if anomalous, shift status to `IDLE_LOST`), or run it via a background sweep loop every 30 seconds for all wheelchairs.
    - For the hackathon, we'll explicitly trigger an anomaly if a wheelchair sits purely stationary in a corridor zone for >15 minutes.
  </action>
  <verify>Manually insert an anomalous scenario in DB and ensure the model flags it.</verify>
  <done>Anomaly detector successfully flags rogue stationary wheelchairs.</done>
</task>

## Success Criteria
- [x] `IsolationForest` trained on load
- [x] System automatically shifts lost wheelchairs to `IDLE_LOST`
