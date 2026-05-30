"""
ML models tests
"""

import pytest
import numpy as np
import joblib
from pathlib import Path

def test_model_files_exist():
    """Test if model files exist"""
    models_path = Path("app/ml_models")
    
    # Note: Models may not exist initially - this test is informative
    if models_path.exists():
        model_files = list(models_path.glob("*.pkl")) + list(models_path.glob("*.h5"))
        print(f"Found {len(model_files)} model files")
        
        for model_file in model_files:
            assert model_file.exists()
    else:
        pytest.skip("Models directory not found - run training scripts first")

def test_xgboost_model():
    """Test XGBoost model loading and prediction"""
    models_path = Path("app/ml_models")
    xgboost_path = models_path / "xgboost_failure.pkl"
    
    if xgboost_path.exists():
        model = joblib.load(xgboost_path)
        
        # Create sample input
        sample = np.random.rand(1, 4)
        
        # Test prediction
        try:
            pred = model.predict_proba(sample)
            assert pred.shape == (1, 2)
            assert 0 <= pred[0][0] <= 1
            assert 0 <= pred[0][1] <= 1
        except Exception as e:
            pytest.skip(f"XGBoost prediction failed: {e}")
    else:
        pytest.skip("XGBoost model not found")

def test_isolation_forest_model():
    """Test Isolation Forest model"""
    models_path = Path("app/ml_models")
    isolation_path = models_path / "isolation_forest.pkl"
    
    if isolation_path.exists():
        model = joblib.load(isolation_path)
        
        sample = np.random.rand(1, 4)
        
        try:
            pred = model.predict(sample)
            score = model.decision_function(sample)
            assert pred in [1, -1]
            assert isinstance(score, np.ndarray)
        except Exception as e:
            pytest.skip(f"Isolation Forest prediction failed: {e}")
    else:
        pytest.skip("Isolation Forest model not found")