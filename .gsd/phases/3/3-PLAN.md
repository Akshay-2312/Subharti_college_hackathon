---
phase: 3
plan: 3
wave: 2
---

# Plan 3.3: Predictive Maintenance (Logistic Regression)

## Objective
Train a Logistic Regression model to predict the probability of wheelchair failure based on age, usage cycles, and maintenance history, assigning `MAINTENANCE` status autonomously.

## Context
- `Backend/ai/predictive_maintenance.py`

## Tasks

<task type="auto">
  <name>Logistic Regression Predictor</name>
  <files>
    Backend/ai/predictive_maintenance.py
    Backend/main.py
  </files>
  <action>
    - Create `Backend/ai/predictive_maintenance.py`.
    - Define `LogisticRegression` that maps `[age_months, usage_count, days_since_maintenance]` -> `failure_probability`.
    - Train on a synthetic dataset representing standard breakdown curves.
    - Create a background sweep occurring every 60 seconds (or triggered via GET /ai/health) to run all `AVAILABLE` wheelchairs through the regression.
    - Any wheelchair crossing an 80% failure threshold is shifted to `MAINTENANCE` and removed from active booking.
  </action>
  <verify>Push a wheelchair's age to 36 months, usage to 1000+, and verify it gets flagged.</verify>
  <done>Predictive maintenance handles degradation modeling seamlessly.</done>
</task>

## Success Criteria
- [ ] Logistic Model evaluates multi-variate factors
- [ ] High-risk wheelchairs are automatically assigned `MAINTENANCE` status constraint
