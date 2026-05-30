"""
API endpoint tests
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
    assert "Industrial Predictive Maintenance" in response.json()["message"]

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_prediction_endpoint():
    """Test prediction endpoint"""
    payload = {
        "machine_id": "TEST-001",
        "sensor_data": {
            "temperature": 75.5,
            "vibration": 0.45,
            "pressure": 101.3,
            "rpm": 1500
        },
        "save_to_db": False
    }
    
    response = client.post("/api/v1/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "failure_probability" in data
    assert "risk_level" in data
    assert 0 <= data["failure_probability"] <= 1

def test_rul_endpoint():
    """Test RUL endpoint"""
    payload = {
        "machine_id": "TEST-001",
        "current_cycle": 100,
        "sensor_history": [
            {
                "temperature": 75.0,
                "vibration": 0.4,
                "pressure": 101.3,
                "rpm": 1500
            }
            for _ in range(20)
        ],
        "save_to_db": False
    }
    
    response = client.post("/api/v1/rul", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "estimated_rul" in data
    assert "maintenance_urgency" in data

def test_anomaly_endpoint():
    """Test anomaly detection endpoint"""
    payload = {
        "machine_id": "TEST-001",
        "sensor_data": {
            "temperature": 75.5,
            "vibration": 0.45,
            "pressure": 101.3,
            "rpm": 1500
        },
        "save_to_db": False
    }
    
    response = client.post("/api/v1/anomaly", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "is_anomaly" in data
    assert "anomaly_score" in data

def test_dashboard_metrics():
    """Test dashboard metrics endpoint"""
    response = client.get("/api/v1/dashboard/metrics")
    assert response.status_code == 200
    data = response.json()
    assert "health_score" in data
    assert "active_machines" in data

def test_invalid_prediction():
    """Test prediction with invalid data"""
    payload = {
        "machine_id": "TEST-001",
        "sensor_data": {
            "temperature": 500,  # Out of range
            "vibration": 0.45,
            "pressure": 101.3,
            "rpm": 1500
        }
    }
    
    response = client.post("/api/v1/predict", json=payload)
    # Should still work but with clamped values
    assert response.status_code == 200