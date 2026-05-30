"""
Service layer tests
"""

import pytest
import numpy as np
from app.services.ml_service import MLService
from app.services.data_processor import DataProcessor
import pandas as pd

@pytest.mark.asyncio
async def test_ml_service_prediction():
    """Test ML service prediction functionality"""
    ml_service = MLService()
    
    # Test with dummy features
    features = np.array([[75.0, 0.5, 101.3, 1500.0]])
    result = await ml_service.predict_failure(features)
    
    assert "probability" in result
    assert "is_failure_risk" in result
    assert 0 <= result["probability"] <= 1

@pytest.mark.asyncio
async def test_ml_service_anomaly():
    """Test ML service anomaly detection"""
    ml_service = MLService()
    
    features = np.array([[75.0, 0.5, 101.3, 1500.0]])
    result = await ml_service.detect_anomaly(features)
    
    assert "is_anomaly" in result
    assert "anomaly_score" in result
    assert 0 <= result["anomaly_score"] <= 1

def test_data_processor():
    """Test data processor"""
    processor = DataProcessor()
    
    # Create test DataFrame
    df = pd.DataFrame({
        'timestamp': ['2024-01-01 00:00:00', '2024-01-01 00:01:00'],
        'temperature': [75.0, 76.0],
        'vibration': [0.4, 0.5],
        'pressure': [101.3, 101.4],
        'rpm': [1500, 1510]
    })
    
    processed = processor.process_batch(df)
    
    assert 'temperature_delta' in processed.columns
    assert 'health_index' in processed.columns
    assert len(processed) == len(df)

def test_data_processor_missing_values():
    """Test data processor with missing values"""
    processor = DataProcessor()
    
    df = pd.DataFrame({
        'temperature': [75.0, None, 77.0],
        'vibration': [0.4, 0.5, None],
        'pressure': [101.3, 101.4, 101.5],
        'rpm': [1500, 1510, 1520]
    })
    
    processed = processor._handle_missing_values(df)
    
    assert processed.isnull().sum().sum() == 0

def test_health_score_calculation():
    """Test health score calculation"""
    from app.utils.helpers import calculate_health_score
    
    # Ideal conditions
    score = calculate_health_score(75, 0.3, 101.3, 1500)
    assert score >= 80
    
    # Poor conditions
    score = calculate_health_score(100, 2.0, 95, 2000)
    assert score <= 50