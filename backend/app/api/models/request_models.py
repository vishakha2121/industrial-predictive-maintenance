"""
Pydantic request models for API validation
"""

from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict, Any
from datetime import datetime
import numpy as np

class SensorDataRequest(BaseModel):
    """Individual sensor reading"""
    temperature: float = Field(..., ge=0, le=200, description="Temperature in Celsius")
    vibration: float = Field(..., ge=0, le=10, description="Vibration amplitude in mm/s")
    pressure: float = Field(..., ge=0, le=200, description="Pressure in PSI")
    rpm: float = Field(..., ge=0, le=10000, description="Rotations per minute")
    
    class Config:
        json_schema_extra = {
            "example": {
                "temperature": 75.5,
                "vibration": 0.45,
                "pressure": 101.3,
                "rpm": 1500
            }
        }

class PredictionRequest(BaseModel):
    """Request model for failure prediction"""
    machine_id: str = Field(..., description="Unique machine identifier")
    sensor_data: SensorDataRequest = Field(..., description="Current sensor readings")
    timestamp: Optional[datetime] = Field(default_factory=datetime.now)
    save_to_db: bool = Field(default=True, description="Save prediction to database")
    
    def get_feature_vector(self) -> np.ndarray:
        """Convert to numpy array for ML model"""
        return np.array([
            self.sensor_data.temperature,
            self.sensor_data.vibration,
            self.sensor_data.pressure,
            self.sensor_data.rpm
        ]).reshape(1, -1)

class BatchPredictionRequest(BaseModel):
    """Request model for batch predictions"""
    machine_id: str
    sensor_readings: List[SensorDataRequest]
    save_results: bool = Field(default=False)
    
    @validator('sensor_readings')
    def validate_batch_size(cls, v):
        if len(v) > 1000:
            raise ValueError('Batch size cannot exceed 1000 readings')
        return v

class RULRequest(BaseModel):
    """Request model for RUL estimation"""
    machine_id: str
    current_cycle: int = Field(..., ge=0, description="Current operational cycle")
    sensor_history: List[SensorDataRequest] = Field(..., description="Historical sensor readings")
    save_to_db: bool = Field(default=True)
    
    @validator('sensor_history')
    def validate_history(cls, v):
        if len(v) < 10:
            raise ValueError('Need at least 10 historical readings for accurate RUL')
        return v

class AnomalyDetectionRequest(BaseModel):
    """Request model for anomaly detection"""
    machine_id: str
    sensor_data: SensorDataRequest
    timestamp: Optional[datetime] = Field(default_factory=datetime.now)
    historical_context: Optional[List[SensorDataRequest]] = None
    threshold: float = Field(default=0.1, ge=0, le=1)
    save_to_db: bool = Field(default=True)
    
    def get_sensor_array(self) -> np.ndarray:
        """Convert to numpy array"""
        return np.array([
            self.sensor_data.temperature,
            self.sensor_data.vibration,
            self.sensor_data.pressure,
            self.sensor_data.rpm
        ]).reshape(1, -1)