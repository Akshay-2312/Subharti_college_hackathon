"""
Predictive Maintenance Engine (Logistic Regression)
Forecasts wheelchair breakdowns utilizing metrics: age_months, usage_count, days_since_maintenance
"""
import numpy as np
from sklearn.linear_model import LogisticRegression
from datetime import datetime, timezone

from Backend.models import Wheelchair, WheelchairStatus, AuditLog

_maintenance_model = None

def train_maintenance_model():
    """Trains the Logistic Regression model on a synthetic lifecycle dataset."""
    global _maintenance_model
    np.random.seed(42)
    
    # Healthy wheelchairs: 0-24 months old, 0-300 uses, maintained 0-30 days ago
    n_healthy = 800
    healthy_age = np.random.uniform(0, 24, n_healthy)
    healthy_usage = np.random.uniform(0, 300, n_healthy)
    healthy_days_maint = np.random.uniform(0, 30, n_healthy)
    healthy_labels = np.zeros(n_healthy)
    
    # Failing wheelchairs: 36-60 months old, 800-1500 uses, maintained 90-365 days ago
    n_failing = 200
    failing_age = np.random.uniform(36, 60, n_failing)
    failing_usage = np.random.uniform(800, 1500, n_failing)
    failing_days_maint = np.random.uniform(90, 365, n_failing)
    failing_labels = np.ones(n_failing)
    
    X = np.vstack([
        np.column_stack((healthy_age, healthy_usage, healthy_days_maint)),
        np.column_stack((failing_age, failing_usage, failing_days_maint))
    ])
    y = np.concatenate([healthy_labels, failing_labels])
    
    _maintenance_model = LogisticRegression(random_state=42)
    _maintenance_model.fit(X, y)
    print("[AI] LogisticRegression Predictive Maintenance Model trained.")

def sweep_maintenance(db_session):
    """
    Evaluates wheelchairs against the degradation regression curve.
    Moves it to MAINTENANCE if breakdown probability > 80%.
    """
    if _maintenance_model is None:
        return
        
    wcs = db_session.query(Wheelchair).filter(
        Wheelchair.status.in_([WheelchairStatus.AVAILABLE, WheelchairStatus.NEEDS_CLEANING])
    ).all()
    
    if not wcs:
        return
        
    now = datetime.now(timezone.utc)
    
    # Build feature array
    X_test = []
    for wc in wcs:
        days_maint = (now - wc.last_maintained).total_seconds() / 86400.0 if wc.last_maintained else 0.0
        X_test.append([wc.age_months, wc.usage_count, days_maint])
        
    probabilities = _maintenance_model.predict_proba(X_test)[:, 1] # Probability of class 1 (failing)
    
    flagged_count = 0
    for i, wc in enumerate(wcs):
        if probabilities[i] > 0.80:
            wc.status = WheelchairStatus.MAINTENANCE
            audit = AuditLog(
                wheelchair_id=wc.wheelchair_id,
                action="PREDICTIVE_MAINTENANCE_FLAGGED",
                details=f"Breakdown Probability {(probabilities[i]*100):.1f}%. Sent to MAINTENANCE pool."
            )
            db_session.add(audit)
            flagged_count += 1
            
    if flagged_count > 0:
        db_session.commit()
