"""
Anomaly Detection Routes
"""

from fastapi import APIRouter, HTTPException, Depends, BackgroundTasks
from typing import List, Dict, Any
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import logging

from app.api.models.request_models import AnomalyDetectionRequest
from app.api.models.response_models import AnomalyResponse, AnomalyBatchResponse
from app.services.anomaly_service import AnomalyService
from app.services.ml_service import MLService
from app.dependencies import get_db, get_ml_service
from app.core.database import SessionLocal
from app.models.anomaly_log import AnomalyLog
from app.models.sensor_data import SensorData

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post(
    "/anomaly",
    response_model=AnomalyResponse,
    summary="Detect sensor anomalies",
    description="Detects anomalies in real-time sensor data"
)
async def detect_anomaly(
    request: AnomalyDetectionRequest,
    ml_service = Depends(get_ml_service),
    db: SessionLocal = Depends(get_db)
):
    """
    Detect anomalies in sensor readings
    
    - **current_reading**: Current sensor values
    - **historical_context**: Optional historical data for comparison
    - **threshold**: Sensitivity threshold (default: 0.1)
    
    Returns anomaly score and affected sensors
    """
    try:
        # Get current sensor values
        current_values = request.get_sensor_array()
        
        # Detect anomalies using Isolation Forest
        anomaly_result = await ml_service.detect_anomaly(current_values)
        
        # Identify which sensors are anomalous
        affected_sensors = identify_anomalous_sensors(
            current_values,
            anomaly_result["feature_contributions"]
        )
        
        # Determine severity
        anomaly_score = anomaly_result["anomaly_score"]
        if anomaly_score > 0.8:
            severity = "CRITICAL"
            alert_message = "Critical anomaly detected! Immediate action required."
        elif anomaly_score > 0.5:
            severity = "HIGH"
            alert_message = "Significant anomaly detected. Investigate soon."
        elif anomaly_score > 0.3:
            severity = "MEDIUM"
            alert_message = "Minor anomaly detected. Monitor closely."
        else:
            severity = "LOW"
            alert_message = "Normal operation with slight deviation."
        
        # Create response
        response = AnomalyResponse(
            machine_id=request.machine_id,
            timestamp=request.timestamp,
            is_anomaly=anomaly_result["is_anomaly"],
            anomaly_score=anomaly_score,
            severity=severity,
            affected_sensors=affected_sensors,
            alert_message=alert_message,
            recommended_action=get_recommended_action(severity, affected_sensors)
        )
        
        # Save to database if anomaly detected
        if request.save_to_db and response.is_anomaly and db:
            anomaly_log = AnomalyLog(
                machine_id=request.machine_id,
                timestamp=request.timestamp,
                anomaly_score=anomaly_score,
                severity=severity,
                affected_sensors=",".join(affected_sensors),
                sensor_data=request.sensor_data
            )
            db.add(anomaly_log)
            db.commit()
        
        return response
        
    except Exception as e:
        logger.error(f"Anomaly detection error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Anomaly detection failed: {str(e)}")

@router.post(
    "/anomaly/batch",
    response_model=AnomalyBatchResponse,
    summary="Batch anomaly detection",
    description="Detect anomalies in historical sensor data"
)
async def batch_detect_anomaly(
    request: List[AnomalyDetectionRequest],
    background_tasks: BackgroundTasks,
    ml_service = Depends(get_ml_service)
):
    """
    Batch anomaly detection for multiple sensor readings
    
    Useful for analyzing historical data and finding patterns
    """
    try:
        anomalies = []
        anomaly_count = 0
        
        for reading in request:
            current_values = reading.get_sensor_array()
            result = await ml_service.detect_anomaly(current_values)
            
            if result["is_anomaly"]:
                anomaly_count += 1
                anomalies.append({
                    "timestamp": reading.timestamp,
                    "anomaly_score": result["anomaly_score"],
                    "sensor_values": reading.sensor_data
                })
        
        # Calculate statistics
        anomaly_percentage = (anomaly_count / len(request)) * 100 if request else 0
        
        response = AnomalyBatchResponse(
            total_readings=len(request),
            anomaly_count=anomaly_count,
            anomaly_percentage=anomaly_percentage,
            anomalies=anomalies,
            summary=f"Found {anomaly_count} anomalies in {len(request)} readings"
        )
        
        # Process in background for large batches
        if len(request) > 1000:
            background_tasks.add_task(process_large_batch, request, ml_service)
        
        return response
        
    except Exception as e:
        logger.error(f"Batch anomaly error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Batch anomaly detection failed: {str(e)}")

@router.get(
    "/anomaly/history/{machine_id}",
    response_model=List[AnomalyResponse],
    summary="Get anomaly history",
    description="Retrieve historical anomalies for a machine"
)
async def get_anomaly_history(
    machine_id: str,
    start_date: datetime = None,
    end_date: datetime = None,
    limit: int = 100,
    db: SessionLocal = Depends(get_db)
):
    """Get historical anomalies for a machine"""
    try:
        query = db.query(AnomalyLog).filter(AnomalyLog.machine_id == machine_id)
        
        if start_date:
            query = query.filter(AnomalyLog.timestamp >= start_date)
        if end_date:
            query = query.filter(AnomalyLog.timestamp <= end_date)
        
        anomalies = query.order_by(AnomalyLog.timestamp.desc()).limit(limit).all()
        
        return [
            AnomalyResponse(
                machine_id=a.machine_id,
                timestamp=a.timestamp,
                is_anomaly=True,
                anomaly_score=a.anomaly_score,
                severity=a.severity,
                affected_sensors=a.affected_sensors.split(",") if a.affected_sensors else [],
                alert_message=f"Anomaly detected with score {a.anomaly_score}",
                recommended_action="Check sensor readings"
            )
            for a in anomalies
        ]
        
    except Exception as e:
        logger.error(f"Anomaly history error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get history: {str(e)}")

@router.get(
    "/anomaly/statistics/{machine_id}",
    summary="Get anomaly statistics",
    description="Statistical summary of anomalies"
)
async def get_anomaly_statistics(
    machine_id: str,
    days: int = 30,
    db: SessionLocal = Depends(get_db)
):
    """Get anomaly statistics for a machine"""
    try:
        start_date = datetime.now() - timedelta(days=days)
        
        anomalies = db.query(AnomalyLog).filter(
            AnomalyLog.machine_id == machine_id,
            AnomalyLog.timestamp >= start_date
        ).all()
        
        # Calculate statistics
        total_anomalies = len(anomalies)
        severity_counts = {
            "CRITICAL": sum(1 for a in anomalies if a.severity == "CRITICAL"),
            "HIGH": sum(1 for a in anomalies if a.severity == "HIGH"),
            "MEDIUM": sum(1 for a in anomalies if a.severity == "MEDIUM"),
            "LOW": sum(1 for a in anomalies if a.severity == "LOW")
        }
        
        # Average anomaly score
        avg_score = np.mean([a.anomaly_score for a in anomalies]) if anomalies else 0
        
        return {
            "machine_id": machine_id,
            "period_days": days,
            "total_anomalies": total_anomalies,
            "anomalies_per_day": total_anomalies / days if days > 0 else 0,
            "severity_distribution": severity_counts,
            "average_anomaly_score": avg_score,
            "trend": "INCREASING" if total_anomalies > days * 0.5 else "STABLE" if total_anomalies > days * 0.2 else "DECREASING"
        }
        
    except Exception as e:
        logger.error(f"Statistics error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get statistics: {str(e)}")

def identify_anomalous_sensors(current_values: np.ndarray, contributions: np.ndarray) -> List[str]:
    """Identify which sensors are contributing to the anomaly"""
    sensor_names = ['temperature', 'vibration', 'pressure', 'rpm']
    
    # If contributions available, use them
    if contributions is not None and len(contributions) == len(sensor_names):
        threshold = np.percentile(np.abs(contributions), 80)
        anomalous_indices = np.where(np.abs(contributions) > threshold)[0]
        return [sensor_names[i] for i in anomalous_indices]
    
    # Otherwise use z-score method
    z_scores = np.abs((current_values - np.mean(current_values)) / (np.std(current_values) + 1e-6))
    anomalous_indices = np.where(z_scores > 2)[0]
    return [sensor_names[i] for i in anomalous_indices]

def get_recommended_action(severity: str, affected_sensors: List[str]) -> str:
    """Get recommended action based on anomaly severity"""
    sensor_str = ", ".join(affected_sensors)
    
    if severity == "CRITICAL":
        return f"Immediately inspect sensors: {sensor_str}. Shut down machine if necessary."
    elif severity == "HIGH":
        return f"Schedule urgent inspection for sensors: {sensor_str}"
    elif severity == "MEDIUM":
        return f"Monitor sensors: {sensor_str} closely. Plan maintenance soon."
    else:
        return f"Continue monitoring sensors: {sensor_str}. No immediate action required."

async def process_large_batch(readings: List[Dict], ml_service):
    """Background task for processing large batches"""
    logger.info(f"Processing large batch of {len(readings)} readings in background")
    # Process in chunks to avoid memory issues
    chunk_size = 1000
    for i in range(0, len(readings), chunk_size):
        chunk = readings[i:i+chunk_size]
        for reading in chunk:
            try:
                await ml_service.detect_anomaly(reading.get_sensor_array())
            except Exception as e:
                logger.error(f"Error processing reading: {e}")
        logger.info(f"Processed chunk {i//chunk_size + 1}")