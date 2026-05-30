"""
File Upload Routes for CSV and sensor data
"""

from fastapi import APIRouter, HTTPException, Depends, UploadFile, File, BackgroundTasks
from fastapi.responses import JSONResponse
from typing import List, Dict, Any
import pandas as pd
import numpy as np
import json
from datetime import datetime
import io
import logging
import aiofiles
from pathlib import Path

from app.dependencies import get_db, get_ml_service
from app.core.database import SessionLocal
from app.services.data_processor import DataProcessor
from app.services.prediction_service import PredictionService
from app.config import settings

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post(
    "/upload/csv",
    summary="Upload CSV file",
    description="Upload CSV file containing sensor data"
)
async def upload_csv(
    file: UploadFile = File(...),
    machine_id: str = "default",
    background_tasks: BackgroundTasks = None,
    db: SessionLocal = Depends(get_db)
):
    """
    Upload CSV file with sensor readings
    
    Expected CSV columns: timestamp, temperature, vibration, pressure, rpm
    """
    try:
        # Validate file type
        if not file.filename.endswith('.csv'):
            raise HTTPException(status_code=400, detail="Only CSV files are allowed")
        
        # Read CSV file
        contents = await file.read()
        df = pd.read_csv(io.StringIO(contents.decode('utf-8')))
        
        # Validate required columns
        required_columns = ['timestamp', 'temperature', 'vibration', 'pressure', 'rpm']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            raise HTTPException(
                status_code=400,
                detail=f"Missing required columns: {missing_columns}"
            )
        
        # Process data
        data_processor = DataProcessor()
        processed_df = data_processor.process_batch(df)
        
        # Add machine_id
        processed_df['machine_id'] = machine_id
        
        # Save to database (simplified - in production use bulk insert)
        from app.models.sensor_data import SensorData
        
        for _, row in processed_df.iterrows():
            sensor_record = SensorData(
                machine_id=machine_id,
                timestamp=datetime.fromisoformat(row['timestamp']) if isinstance(row['timestamp'], str) else row['timestamp'],
                temperature=float(row['temperature']),
                vibration=float(row['vibration']),
                pressure=float(row['pressure']),
                rpm=float(row['rpm']),
                status="NORMAL"
            )
            db.add(sensor_record)
        
        db.commit()
        
        # Save file locally (optional)
        file_path = settings.get_data_path() / "raw" / f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"
        async with aiofiles.open(file_path, 'wb') as out_file:
            await out_file.write(contents)
        
        # Process in background if needed
        if background_tasks:
            background_tasks.add_task(
                process_uploaded_data,
                processed_df,
                machine_id
            )
        
        return {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "rows": len(df),
            "machine_id": machine_id,
            "columns": list(df.columns),
            "file_path": str(file_path)
        }
        
    except pd.errors.EmptyDataError:
        raise HTTPException(status_code=400, detail="CSV file is empty")
    except pd.errors.ParserError:
        raise HTTPException(status_code=400, detail="Invalid CSV format")
    except Exception as e:
        logger.error(f"Upload error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@router.post(
    "/upload/json",
    summary="Upload JSON data",
    description="Upload JSON array of sensor readings"
)
async def upload_json(
    data: List[Dict[str, Any]],
    machine_id: str = "default",
    db: SessionLocal = Depends(get_db)
):
    """
    Upload JSON array with sensor readings
    
    Expected format:
    [
        {
            "timestamp": "2024-01-01T00:00:00",
            "temperature": 75.5,
            "vibration": 0.5,
            "pressure": 101.3,
            "rpm": 1500
        }
    ]
    """
    try:
        # Convert to DataFrame
        df = pd.DataFrame(data)
        
        # Validate required columns
        required_columns = ['timestamp', 'temperature', 'vibration', 'pressure', 'rpm']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            raise HTTPException(
                status_code=400,
                detail=f"Missing required fields: {missing_columns}"
            )
        
        # Process data
        data_processor = DataProcessor()
        processed_df = data_processor.process_batch(df)
        processed_df['machine_id'] = machine_id
        
        # Save to database
        from app.models.sensor_data import SensorData
        
        for _, row in processed_df.iterrows():
            sensor_record = SensorData(
                machine_id=machine_id,
                timestamp=datetime.fromisoformat(row['timestamp']) if isinstance(row['timestamp'], str) else row['timestamp'],
                temperature=float(row['temperature']),
                vibration=float(row['vibration']),
                pressure=float(row['pressure']),
                rpm=float(row['rpm']),
                status="NORMAL"
            )
            db.add(sensor_record)
        
        db.commit()
        
        return {
            "message": "JSON data uploaded successfully",
            "records": len(data),
            "machine_id": machine_id
        }
        
    except Exception as e:
        logger.error(f"JSON upload error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@router.post(
    "/upload/batch-process",
    summary="Batch process uploaded file",
    description="Upload and immediately process predictions"
)
async def batch_process_upload(
    file: UploadFile = File(...),
    machine_id: str = "default",
    ml_service = Depends(get_ml_service),
    db: SessionLocal = Depends(get_db)
):
    """
    Upload CSV and immediately run predictions
    """
    try:
        # Read and process file
        contents = await file.read()
        df = pd.read_csv(io.StringIO(contents.decode('utf-8')))
        
        # Run predictions
        predictions = []
        anomalies = []
        
        for _, row in df.head(100).iterrows():  # Limit to first 100 rows for performance
            features = np.array([
                row['temperature'],
                row['vibration'],
                row['pressure'],
                row['rpm']
            ]).reshape(1, -1)
            
            # Get prediction
            pred_result = await ml_service.predict_failure(features)
            anomaly_result = await ml_service.detect_anomaly(features)
            
            predictions.append({
                "timestamp": row['timestamp'],
                "failure_probability": pred_result["probability"]
            })
            
            if anomaly_result["is_anomaly"]:
                anomalies.append({
                    "timestamp": row['timestamp'],
                    "anomaly_score": anomaly_result["anomaly_score"]
                })
        
        return {
            "machine_id": machine_id,
            "total_processed": len(df.head(100)),
            "predictions": predictions,
            "anomalies_detected": len(anomalies),
            "anomaly_details": anomalies[:20],  # Limit to first 20 anomalies
            "summary": {
                "avg_failure_probability": np.mean([p["failure_probability"] for p in predictions]),
                "max_failure_probability": max([p["failure_probability"] for p in predictions]),
                "anomaly_rate": len(anomalies) / len(df.head(100)) if len(df.head(100)) > 0 else 0
            }
        }
        
    except Exception as e:
        logger.error(f"Batch process error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

async def process_uploaded_data(df: pd.DataFrame, machine_id: str):
    """Background task to process uploaded data"""
    try:
        logger.info(f"Processing uploaded data for machine {machine_id}: {len(df)} rows")
        
        # Add additional processing logic here
        # For example: run predictions, detect anomalies, update statistics
        
        logger.info(f"Finished processing for machine {machine_id}")
    except Exception as e:
        logger.error(f"Background processing error: {str(e)}")