"""
Pydantic response models for API
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

class PredictionResponse(BaseModel):
    """Response for failure prediction"""
    machine_id: str
    timestamp: datetime
    failure_probability: float = Field(..., ge=0, le=1)
    risk_level: str = Field(..., pattern="^(LOW|MEDIUM|HIGH)$")
    recommendation: str
    contributing_factors: List[str] = []
    
    class Config:
        json_schema_extra = {
            "example": {
                "machine_id": "M-001",
                "timestamp": "2024-01-01T12:00:00",
                "failure_probability": 0.75,
                "risk_level": "HIGH",
                "recommendation": "Schedule immediate maintenance",
                "contributing_factors": ["high_vibration", "temperature_spike"]
            }
        }

class BatchPredictionResponse(BaseModel):
    """Response for batch predictions"""
    total_predictions: int
    predictions: List[Dict[str, Any]]
    average_risk: float
    max_risk: float
    min_risk: float

class RULResponse(BaseModel):
    """Response for RUL estimation"""
    machine_id: str
    current_cycle: int
    estimated_rul: float = Field(..., description="Estimated remaining useful life in hours/cycles")
    confidence_lower: float
    confidence_upper: float
    confidence_level: float = Field(0.95, description="Confidence level (0-1)")
    maintenance_urgency: str = Field(..., pattern="^(CRITICAL|HIGH|MEDIUM|LOW)$")
    recommended_action: str
    timestamp: datetime

class AnomalyResponse(BaseModel):
    """Response for anomaly detection"""
    machine_id: str
    timestamp: datetime
    is_anomaly: bool
    anomaly_score: float = Field(..., ge=0, le=1)
    severity: str = Field(..., pattern="^(CRITICAL|HIGH|MEDIUM|LOW)$")
    affected_sensors: List[str]
    alert_message: str
    recommended_action: str

class AnomalyBatchResponse(BaseModel):
    """Response for batch anomaly detection"""
    total_readings: int
    anomaly_count: int
    anomaly_percentage: float
    anomalies: List[Dict[str, Any]]
    summary: str

class ErrorResponse(BaseModel):
    """Standard error response"""
    error: str
    detail: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)
    status_code: int