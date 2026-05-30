"""
Generate sample sensor data for training and testing
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path
import random
import os

def generate_sample_data(num_machines: int = 3, days: int = 7, save: bool = True):
    """
    Generate synthetic sensor data for multiple machines
    
    Args:
        num_machines: Number of machines to generate data for
        days: Number of days of data
        save: Whether to save to CSV
    """
    
    data = []
    start_date = datetime.now() - timedelta(days=days)
    
    for machine_id in range(1, num_machines + 1):
        # Base parameters for this machine
        base_temp = random.uniform(70, 80)
        base_vib = random.uniform(0.2, 0.5)
        base_pressure = random.uniform(100, 102)
        base_rpm = random.uniform(1400, 1600)
        
        # Degradation rate (some machines degrade faster)
        degradation_rate = random.uniform(0, 0.03)
        
        for day in range(days):
            for hour in range(8, 20, 2):  # Every 2 hours from 8 AM to 8 PM
                timestamp = start_date + timedelta(days=day, hours=hour)
                
                # Calculate degradation factor
                degradation = 1 + (degradation_rate * day)
                
                # Add daily cycle
                daily_cycle = 2 * np.sin(2 * np.pi * hour / 24)
                
                # Generate values with noise
                temperature = base_temp + daily_cycle + (degradation - 1) * 10 + random.gauss(0, 1)
                vibration = base_vib + (degradation - 1) * 0.5 + random.gauss(0, 0.05)
                pressure = base_pressure - (degradation - 1) * 2 + random.gauss(0, 0.5)
                rpm = base_rpm + random.gauss(0, 20)
                
                # Calculate health score
                health_score = calculate_health(temperature, vibration, pressure, rpm)
                
                # Determine if failure occurs (based on health)
                failure_soon = health_score < 30
                
                data.append({
                    "machine_id": f"M-{machine_id:03d}",
                    "timestamp": timestamp,
                    "temperature": round(temperature, 2),
                    "vibration": round(vibration, 3),
                    "pressure": round(pressure, 2),
                    "rpm": round(rpm, 0),
                    "health_score": round(health_score, 2),
                    "failure_soon": failure_soon
                })
    
    df = pd.DataFrame(data)
    
    if save:
        # Save to CSV
        output_dir = Path("data/sample_data")
        output_dir.mkdir(parents=True, exist_ok=True)
        
        output_path = output_dir / "sensor_data.csv"
        df.to_csv(output_path, index=False)
        print(f"Saved {len(df)} records to {output_path}")
        
        # Also save a smaller version for quick testing
        if len(df) > 1000:
            sample_df = df.sample(n=1000)
            sample_path = output_dir / "sensor_data_sample.csv"
            sample_df.to_csv(sample_path, index=False)
            print(f"Saved 1000 sample records to {sample_path}")
    
    return df

def calculate_health(temp, vib, pressure, rpm):
    """Calculate health score"""
    temp_score = max(0, 100 - abs(temp - 75) * 2)
    vib_score = max(0, 100 - vib * 20)
    pressure_score = max(0, 100 - abs(pressure - 101.3) * 5)
    rpm_score = max(0, 100 - abs(rpm - 1500) / 15)
    
    health = (temp_score * 0.3 + vib_score * 0.4 + pressure_score * 0.2 + rpm_score * 0.1)
    return min(100, max(0, health))

if __name__ == "__main__":
    generate_sample_data(num_machines=3, days=7)