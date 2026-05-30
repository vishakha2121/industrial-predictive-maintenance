"""
Train Prophet model for time series forecasting
"""

import pandas as pd
import numpy as np
from prophet import Prophet
import joblib
from pathlib import Path

def train_prophet_model(data_path: str = None):
    """
    Train Prophet model for sensor time series forecasting
    """
    
    if data_path is None:
        data_path = Path("data/sample_data/sensor_data.csv")
    
    if not Path(data_path).exists():
        print(f"Data file not found: {data_path}")
        return None
    
    # Load data
    df = pd.read_csv(data_path)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Prepare data for Prophet (needs ds and y columns)
    prophet_data = df[['timestamp', 'temperature']].copy()
    prophet_data.columns = ['ds', 'y']
    
    # Sort by timestamp
    prophet_data = prophet_data.sort_values('ds')
    
    # Train Prophet model
    model = Prophet(
        yearly_seasonality=False,
        weekly_seasonality=True,
        daily_seasonality=True,
        changepoint_prior_scale=0.05
    )
    
    model.fit(prophet_data)
    
    # Make future dataframe
    future = model.make_future_dataframe(periods=48, freq='H')
    forecast = model.predict(future)
    
    # Print forecast summary
    print("Prophet model trained successfully")
    print(f"Forecast shape: {forecast.shape}")
    
    # Save model
    models_dir = Path("app/ml_models")
    models_dir.mkdir(parents=True, exist_ok=True)
    
    with open(models_dir / "prophet_model.pkl", 'wb') as f:
        joblib.dump(model, f)
    
    print(f"Prophet model saved to {models_dir / 'prophet_model.pkl'}")
    
    return model

if __name__ == "__main__":
    train_prophet_model()