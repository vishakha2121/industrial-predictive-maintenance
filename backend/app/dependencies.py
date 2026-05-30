"""
Shared dependencies for FastAPI routes
"""

from fastapi import Request, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import Optional
import logging

from app.core.database import SessionLocal
from app.services.ml_service import MLService
from app.config import settings

logger = logging.getLogger(__name__)

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_ml_service(request: Request) -> MLService:
    """Get ML service instance from app state"""
    if not hasattr(request.app.state, 'ml_service'):
        # Initialize if not exists
        ml_service = MLService()
        ml_service.load_all_models()
        request.app.state.ml_service = ml_service
    
    return request.app.state.ml_service

def get_current_user(token: Optional[str] = None):
    """Get current authenticated user (simplified for demo)"""
    # For demo purposes, return a dummy user
    # In production, implement proper JWT authentication
    if token:
        # Validate token logic here
        return {"user_id": 1, "username": "demo_user"}
    return {"user_id": 1, "username": "demo_user"}

def validate_sensor_data(data: dict) -> bool:
    """Validate sensor data format"""
    required_fields = ["timestamp", "sensor_id", "temperature", "vibration", "pressure", "rpm"]
    return all(field in data for field in required_fields)

class RateLimiter:
    """Simple rate limiter for API endpoints"""
    
    def __init__(self, requests_per_minute: int = 60):
        self.requests_per_minute = requests_per_minute
        self.requests = {}
    
    async def __call__(self, request: Request):
        client_ip = request.client.host
        # Simplified rate limiting logic
        # In production, use Redis or similar
        return True

# Create rate limiter instance
rate_limiter = RateLimiter(requests_per_minute=100)