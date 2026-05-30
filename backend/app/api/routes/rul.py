"""
Remaining Useful Life (RUL) Estimation Routes
"""

from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Any
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import logging

from app.api.models.request_models import RULRequest
from app.api.models.response_models import RULResponse
from app.services.rul_service import RULService
from app.services.ml_service import MLService
from app.dependencies import get_db, get_ml_service
from app.core.database import SessionLocal
from app.models.rul_prediction import RULPrediction

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post(
    "/rul",
    response_model=RULResponse,
    summary="Estimate Remaining Useful Life",
    description="Estimates how many operational hours remain before failure"
)
async def estimate_rul(
    request: RULRequest,
    ml_service = Depends(get_ml_service),
    db: SessionLocal = Depends(get_db)
):
    """
    Estimate RUL based on historical sensor data
    
    - **sensor_history**: Time series of sensor readings
    - **machine_id**: Machine identifier
    - **current_cycle**: Current operational cycle number
    
    Returns estimated RUL in hours/cycles
    """
    try:
        # Extract features from sensor history
        features = extract_rul_features(request.sensor_history)
        
        # Get RUL estimation from LSTM model
        rul_estimation = await ml_service.estimate_rul(features)
        
        # Calculate confidence interval
        confidence_interval = calculate_confidence_interval(rul_estimation)
        
        # Determine maintenance urgency
        if rul_estimation < 10:
            urgency = "CRITICAL"
            maintenance_action = "Immediate shutdown and maintenance required!"
        elif rul_estimation < 50:
            urgency = "HIGH"
            maintenance_action = "Schedule maintenance within 24 hours"
        elif rul_estimation < 100:
            urgency = "MEDIUM"
            maintenance_action = "Plan maintenance for next week"
        else:
            urgency = "LOW"
            maintenance_action = "Normal operation, monitor regularly"
        
        # Create response
        response = RULResponse(
            machine_id=request.machine_id,
            current_cycle=request.current_cycle,
            estimated_rul=rul_estimation,
            confidence_lower=confidence_interval[0],
            confidence_upper=confidence_interval[1],
            confidence_level=0.95,
            maintenance_urgency=urgency,
            recommended_action=maintenance_action,
            timestamp=datetime.now()
        )
        
        # Save to database
        if request.save_to_db and db:
            rul_prediction = RULPrediction(
                machine_id=request.machine_id,
                current_cycle=request.current_cycle,
                estimated_rul=rul_estimation,
                confidence_lower=confidence_interval[0],
                confidence_upper=confidence_interval[1],
                maintenance_urgency=urgency,
                features_used=len(features)
            )
            db.add(rul_prediction)
            db.commit()
        
        return response
        
    except Exception as e:
        logger.error(f"RUL estimation error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"RUL estimation failed: {str(e)}")

@router.post(
    "/rul/lstm",
    response_model=RULResponse,
    summary="LSTM-based RUL estimation",
    description="Uses LSTM deep learning model for RUL prediction"
)
async def estimate_rul_lstm(
    request: RULRequest,
    ml_service = Depends(get_ml_service)
):
    """
    LSTM-based RUL estimation for time series data
    
    Best for capturing temporal dependencies in sensor data
    """
    try:
        # Prepare sequence data for LSTM
        sequence_data = prepare_lstm_sequence(request.sensor_history)
        
        # Get LSTM prediction
        lstm_rul = await ml_service.estimate_rul_lstm(sequence_data)
        
        # Calculate confidence (LSTM typically has lower confidence)
        confidence_interval = calculate_confidence_interval(lstm_rul, std_dev=lstm_rul * 0.15)
        
        return RULResponse(
            machine_id=request.machine_id,
            current_cycle=request.current_cycle,
            estimated_rul=lstm_rul,
            confidence_lower=confidence_interval[0],
            confidence_upper=confidence_interval[1],
            confidence_level=0.90,
            maintenance_urgency="HIGH" if lstm_rul < 50 else "MEDIUM" if lstm_rul < 100 else "LOW",
            recommended_action="LSTM model recommends " + ("immediate attention" if lstm_rul < 50 else "scheduled maintenance"),
            timestamp=datetime.now()
        )
        
    except Exception as e:
        logger.error(f"LSTM RUL error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"LSTM RUL estimation failed: {str(e)}")

@router.get(
    "/rul/history/{machine_id}",
    response_model=List[RULResponse],
    summary="Get RUL history",
    description="Historical RUL predictions for trend analysis"
)
async def get_rul_history(
    machine_id: str,
    limit: int = 50,
    db: SessionLocal = Depends(get_db)
):
    """Get historical RUL predictions"""
    try:
        history = db.query(RULPrediction).filter(
            RULPrediction.machine_id == machine_id
        ).order_by(
            RULPrediction.timestamp.desc()
        ).limit(limit).all()
        
        return [
            RULResponse(
                machine_id=h.machine_id,
                current_cycle=h.current_cycle,
                estimated_rul=h.estimated_rul,
                confidence_lower=h.confidence_lower,
                confidence_upper=h.confidence_upper,
                confidence_level=0.95,
                maintenance_urgency=h.maintenance_urgency,
                recommended_action="Based on historical trend",
                timestamp=h.timestamp
            )
            for h in history
        ]
        
    except Exception as e:
        logger.error(f"RUL history error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get history: {str(e)}")

def extract_rul_features(sensor_history: List[Dict]) -> np.ndarray:
    """Extract features from sensor history for RUL estimation"""
    df = pd.DataFrame(sensor_history)
    
    # Extract statistical features
    features = []
    
    for sensor in ['temperature', 'vibration', 'pressure', 'rpm']:
        if sensor in df.columns:
            features.extend([
                df[sensor].mean(),
                df[sensor].std(),
                df[sensor].min(),
                df[sensor].max(),
                df[sensor].iloc[-1] - df[sensor].iloc[0]  # trend
            ])
    
    return np.array(features)

def prepare_lstm_sequence(sensor_history: List[Dict], sequence_length: int = 50) -> np.ndarray:
    """Prepare sequence data for LSTM model"""
    df = pd.DataFrame(sensor_history)
    sequence_cols = ['temperature', 'vibration', 'pressure', 'rpm']
    
    # Take last sequence_length points
    if len(df) > sequence_length:
        df = df.tail(sequence_length)
    else:
        # Pad with zeros if not enough data
        padding = pd.DataFrame(np.zeros((sequence_length - len(df), len(sequence_cols))), columns=sequence_cols)
        df = pd.concat([padding, df], ignore_index=True)
    
    return df[sequence_cols].values.reshape(1, sequence_length, 4)

def calculate_confidence_interval(rul: float, std_dev: float = None) -> tuple:
    """Calculate 95% confidence interval"""
    if std_dev is None:
        std_dev = rul * 0.1  # Assume 10% standard deviation
    
    z_score = 1.96  # 95% confidence
    margin = z_score * std_dev
    
    lower = max(0, rul - margin)
    upper = rul + margin
    
    return (lower, upper)