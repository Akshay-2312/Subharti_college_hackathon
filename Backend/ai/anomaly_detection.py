"""
Isolation Forest Anomaly Detection
Detects if a wheelchair acts anomalously (e.g. extremely old, very low RSSI, unused)
"""
import numpy as np
from sklearn.ensemble import IsolationForest

from Backend.models import Wheelchair, WheelchairStatus, AuditLog

# We'll maintain a trained singleton
_anomaly_model = None

def train_anomaly_model():
    """Trains the Isolation Forest on synthetic 'normal' wheelchair behavior."""
    global _anomaly_model
    
    # Normal data: usage counts 0 to 500, rssi -30 to -80
    np.random.seed(42)
    normal_usage = np.random.normal(loc=250, scale=100, size=1000)
    normal_usage = np.clip(normal_usage, 0, 1000)
    normal_rssi = np.random.normal(loc=-60, scale=15, size=1000)
    
    # Rare anomalies: usage count > 1000, rssi < -95 (lost in baseline)
    anomalous_usage = np.random.normal(loc=1200, scale=50, size=50)
    anomalous_rssi = np.random.randint(-110, -95, size=50)
    
    X_train = np.column_stack((
        np.concatenate([normal_usage, anomalous_usage]),
        np.concatenate([normal_rssi, anomalous_rssi])
    ))
    
    # isolation forest expects proportion of outliers
    _anomaly_model = IsolationForest(contamination=0.05, random_state=42)
    _anomaly_model.fit(X_train)
    print("[AI] IsolationForest Anomaly Model trained.")

def sweep_anomalies(db_session):
    """
    Scans the database of all active wheelchairs.
    Feeds them into the Isolation Forest.
    If it flags them as anomalies, moves status to IDLE_LOST.
    """
    if _anomaly_model is None:
        return
        
    # Get all wheelchairs that aren't already flagged
    wcs = db_session.query(Wheelchair).filter(
        ~Wheelchair.status.in_([WheelchairStatus.IDLE_LOST, WheelchairStatus.CONDEMNED, WheelchairStatus.MAINTENANCE])
    ).all()
    
    if not wcs:
        return
        
    X_test = np.array([[wc.usage_count, wc.rssi] for wc in wcs])
    predictions = _anomaly_model.predict(X_test)
    
    flagged_count = 0
    for i, wc in enumerate(wcs):
        if predictions[i] == -1:
            wc.status = WheelchairStatus.IDLE_LOST
            audit = AuditLog(
                wheelchair_id=wc.wheelchair_id,
                action="ANOMALY_DETECTED",
                details=f"IsolationForest flagged model as anomaly. (Usage: {wc.usage_count}, RSSI: {wc.rssi})"
            )
            db_session.add(audit)
            flagged_count += 1
            
    if flagged_count > 0:
        db_session.commit()
