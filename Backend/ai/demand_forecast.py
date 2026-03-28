"""
Prophet Demand Forecasting Model
Generates synthetic data and trains an in-memory Prophet model per zone.
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from prophet import Prophet

from Backend.models import ZoneID

# Store active models per zone
_models = {}

def _generate_synthetic_history(zone: ZoneID, days: int = 7) -> pd.DataFrame:
    """Generate fake historical demand data (requests per hour) for training."""
    now = datetime.now()
    dates = [now - timedelta(hours=i) for i in range(days * 24, 0, -1)]
    
    y = []
    for d in dates:
        hour = d.hour
        base_demand = np.random.randint(1, 4)
        
        # Add spikes depending on zone
        if zone in [ZoneID.RAK_OPD, ZoneID.MAIN_HOSPITAL]:
            if 8 <= hour <= 12:
                base_demand += np.random.randint(20, 40)
            elif 13 <= hour <= 16:
                base_demand += np.random.randint(10, 20)
        elif zone == ZoneID.JPNA_TRAUMA:
            base_demand += np.random.randint(15, 30) # Always busy
        else:
            if 9 <= hour <= 17:
                base_demand += np.random.randint(5, 15)
                
        # Add a bit of noise
        base_demand += np.random.randint(-2, 3)
        y.append(max(0, base_demand))
        
    df = pd.DataFrame({"ds": dates, "y": y})
    # Remove timezone info for Prophet
    df['ds'] = df['ds'].dt.tz_localize(None)
    return df

def train_prophet_model(zone: ZoneID):
    """Train a Prophet model for a specific zone with synthetic data."""
    df = _generate_synthetic_history(zone, days=14)
    model = Prophet(yearly_seasonality=False, weekly_seasonality=True, daily_seasonality=True)
    model.fit(df)
    _models[zone] = model
    return model

def initialize_models():
    """Build a model for all zones on app startup."""
    print("[AI] Initializing Prophet Demand Models...")
    for zone in ZoneID:
        train_prophet_model(zone)
    print("[AI] All Prophet models trained and loaded.")

def predict_demand(zone: ZoneID, future_hours: int = 12) -> list[dict]:
    """Predict demand for the next N hours."""
    model = _models.get(zone)
    if not model:
        model = train_prophet_model(zone)
        
    future = model.make_future_dataframe(periods=future_hours, freq='h')
    forecast = model.predict(future)
    
    # Extract only the future predictions
    future_forecast = forecast.tail(future_hours)
    
    predictions = []
    for _, row in future_forecast.iterrows():
        predictions.append({
            "timestamp": row['ds'].isoformat(),
            "predicted_demand": max(0, int(row['yhat'])),
            "lower_bound": max(0, int(row['yhat_lower'])),
            "upper_bound": max(0, int(row['yhat_upper']))
        })
        
    return predictions
