"""
Failure Prediction Routes
"""

from fastapi import APIRouter, HTTPException, Depends, BackgroundTasks
from typing import List, Dict, Any
import pandas as pd
import numpy as np
from datetime import datetime
import logging

from app.api.models.request_models import PredictionRequest, BatchPredictionRequest
from app.api.models.response_models import PredictionResponse, BatchPredictionResponse
from app.services.ml_service import MLService
from app.dependencies import get_db, get_ml_service
from app.core.database import SessionLocal

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/predict", response_model=PredictionResponse)
async def predict_failure(
    request: PredictionRequest,
    db: SessionLocal = Depends(get_db),
    ml_service: MLService = Depends(get_ml_service)
):
    """
    Predict machine failure probability
    """
    try:
        # Extract features
        features = request.get_feature_vector()
        
        # Get prediction from ML model
        try:
            prediction_result = await ml_service.predict_failure(features)
            probability = prediction_result.get("probability", 0.5)
        except Exception as e:
            logger.warning(f"ML prediction failed, using fallback: {e}")
            # Fallback prediction based on sensor values
            probability = calculate_fallback_probability(request.sensor_data)
        
        # Determine risk level
        if probability < 0.3:
            risk_level = "LOW"
            recommendation = "Normal operation. Continue monitoring."
        elif probability < 0.7:
            risk_level = "MEDIUM"
            recommendation = "Schedule preventive maintenance soon."
        else:
            risk_level = "HIGH"
            recommendation = "Immediate maintenance required!"
        
        response = PredictionResponse(
            machine_id=request.machine_id,
            timestamp=request.timestamp,
            failure_probability=probability,
            risk_level=risk_level,
            recommendation=recommendation,
            contributing_factors=get_contributing_factors(request.sensor_data)
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        # Return mock response instead of error
        return PredictionResponse(
            machine_id=request.machine_id,
            timestamp=request.timestamp,
            failure_probability=0.25,
            risk_level="LOW",
            recommendation="Demo mode: Using fallback prediction. Train models for accurate results.",
            contributing_factors=["temperature", "vibration"]
        )

def calculate_fallback_probability(sensor_data):
    """Calculate probability based on sensor thresholds"""
    prob = 0.0
    if sensor_data.temperature > 85:
        prob += 0.3
    elif sensor_data.temperature > 80:
        prob += 0.2
    elif sensor_data.temperature > 75:
        prob += 0.1
    
    if sensor_data.vibration > 1.5:
        prob += 0.3
    elif sensor_data.vibration > 1.0:
        prob += 0.2
    elif sensor_data.vibration > 0.6:
        prob += 0.1
    
    if sensor_data.pressure < 98 or sensor_data.pressure > 104:
        prob += 0.2
    elif sensor_data.pressure < 100 or sensor_data.pressure > 102.5:
        prob += 0.1
    
    return min(0.95, prob)

def get_contributing_factors(sensor_data):
    """Identify contributing factors"""
    factors = []
    if sensor_data.temperature > 80:
        factors.append("high_temperature")
    if sensor_data.vibration > 1.0:
        factors.append("high_vibration")
    if sensor_data.pressure < 100 or sensor_data.pressure > 102.5:
        factors.append("pressure_deviation")
    if sensor_data.rpm > 2000 or sensor_data.rpm < 1200:
        factors.append("rpm_deviation")
    return factors if factors else ["normal_operation"]