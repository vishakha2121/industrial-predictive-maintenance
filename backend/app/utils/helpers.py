"""
Helper utility functions
"""

from datetime import datetime
from typing import Dict, Any, List, Tuple
import numpy as np
import pandas as pd
import json

def format_timestamp(dt: datetime, format: str = "%Y-%m-%d %H:%M:%S") -> str:
    """Format datetime to string"""
    return dt.strftime(format)

def calculate_health_score(
    temperature: float,
    vibration: float,
    pressure: float,
    rpm: float
) -> float:
    """Calculate machine health score (0-100)"""
    
    # Normalize each parameter
    temp_score = max(0, min(100, 100 - abs(temperature - 75) * 2))
    vib_score = max(0, min(100, 100 - vibration * 20))
    press_score = max(0, min(100, 100 - abs(pressure - 101.3) * 5))
    rpm_score = max(0, min(100, 100 - abs(rpm - 1500) / 15))
    
    # Weighted average
    health = (temp_score * 0.3 + vib_score * 0.4 + press_score * 0.2 + rpm_score * 0.1)
    
    return round(health, 2)

def validate_sensor_data(data: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """Validate sensor data dictionary"""
    
    errors = []
    required_fields = ["temperature", "vibration", "pressure", "rpm"]
    
    for field in required_fields:
        if field not in data:
            errors.append(f"Missing field: {field}")
        elif not isinstance(data[field], (int, float)):
            errors.append(f"Invalid type for {field}: expected number")
        else:
            # Range validation
            if field == "temperature" and not (0 <= data[field] <= 200):
                errors.append(f"Temperature out of range (0-200): {data[field]}")
            elif field == "vibration" and not (0 <= data[field] <= 10):
                errors.append(f"Vibration out of range (0-10): {data[field]}")
            elif field == "pressure" and not (0 <= data[field] <= 200):
                errors.append(f"Pressure out of range (0-200): {data[field]}")
            elif field == "rpm" and not (0 <= data[field] <= 10000):
                errors.append(f"RPM out of range (0-10000): {data[field]}")
    
    return len(errors) == 0, errors

def calculate_statistics(data: List[float]) -> Dict[str, float]:
    """Calculate basic statistics for a list of numbers"""
    
    if not data:
        return {
            "mean": 0,
            "std": 0,
            "min": 0,
            "max": 0,
            "median": 0
        }
    
    return {
        "mean": float(np.mean(data)),
        "std": float(np.std(data)),
        "min": float(min(data)),
        "max": float(max(data)),
        "median": float(np.median(data))
    }

def convert_to_serializable(obj: Any) -> Any:
    """Convert non-serializable objects to JSON serializable format"""
    
    if isinstance(obj, datetime):
        return obj.isoformat()
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, np.float32):
        return float(obj)
    elif isinstance(obj, np.float64):
        return float(obj)
    elif isinstance(obj, np.int64):
        return int(obj)
    elif isinstance(obj, pd.Timestamp):
        return obj.isoformat()
    elif isinstance(obj, pd.DataFrame):
        return obj.to_dict(orient="records")
    elif isinstance(obj, pd.Series):
        return obj.to_dict()
    else:
        return obj

def safe_json_dumps(obj: Any) -> str:
    """Safely convert object to JSON string"""
    
    serializable = convert_to_serializable(obj)
    return json.dumps(serializable, default=str)