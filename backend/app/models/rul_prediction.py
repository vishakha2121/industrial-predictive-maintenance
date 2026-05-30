"""
RUL Prediction ORM Model
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean
from sqlalchemy.sql import func
from app.core.database import Base

class RULPrediction(Base):
    """RUL predictions table"""
    
    __tablename__ = "rul_predictions"
    
    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(String(50), nullable=False, index=True)
    current_cycle = Column(Integer, nullable=False)
    estimated_rul = Column(Float, nullable=False)
    confidence_lower = Column(Float, nullable=False)
    confidence_upper = Column(Float, nullable=False)
    maintenance_urgency = Column(String(10), nullable=False)
    features_used = Column(Integer, default=0)
    model_used = Column(String(50), default="XGBoost")
    is_valid = Column(Boolean, default=True)
    timestamp = Column(DateTime, server_default=func.now())
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            "id": self.id,
            "machine_id": self.machine_id,
            "current_cycle": self.current_cycle,
            "estimated_rul": self.estimated_rul,
            "confidence_lower": self.confidence_lower,
            "confidence_upper": self.confidence_upper,
            "maintenance_urgency": self.maintenance_urgency,
            "model_used": self.model_used,
            "is_valid": self.is_valid,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None
        }