---
phase: 3
plan: 1
wave: 1
---

# Plan 3.1: Dependencies & Demand Forecasting (Prophet)

## Objective
Integrate Facebook Prophet for time-series forecasting to predict wheelchair demand across the 7 hospital zones. Ensure the model works instantly by seeding a synthetic history upon startup.

## Context
- `Backend/requirements.txt`
- `Backend/ai/demand_forecast.py`

## Tasks

<task type="auto">
  <name>Install ML Dependencies</name>
  <files>
    Backend/requirements.txt
  </files>
  <action>
    - Add `prophet`, `scikit-learn`, `pandas`, `numpy` to requirements.txt.
    - Run `pip install -r Backend/requirements.txt`.
  </action>
  <verify>prophet and sklearn are importable.</verify>
  <done>Dependencies installed successfully.</done>
</task>

<task type="auto">
  <name>Prophet Demand Model</name>
  <files>
    Backend/ai/demand_forecast.py
    Backend/routes/analytics.py
  </files>
  <action>
    - Create `Backend/ai/demand_forecast.py` with `train_prophet_model()` and `predict_demand(zone)`.
    - Generate 7 days of synthetic hourly demand data focusing on a distinct 8 AM to 11 AM spike for `RAK_OPD` and `MAIN_HOSPITAL`.
    - Train isolated `Prophet` models for each zone dynamically in memory.
    - Update `Backend/routes/analytics.py` to add `GET /analytics/demand-forecast` returning future 12-hour hourly predictions per zone.
  </action>
  <verify>GET /analytics/demand-forecast returns a JSON array of future predictions with expected spikes.</verify>
  <done>Prophet reliably outputs time-series predictions via the REST API.</done>
</task>

## Success Criteria
- [x] Prophet pip package installs successfully
- [x] Synthetic data accurately represents hospital patterns
- [x] /analytics/demand-forecast endpoint returns valid predictions
