"""
Failure Event ORM Model
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, Boolean
from sqlalchemy.sql import func
from app.core.database import Base

class FailureEvent(Base):
    """Failure events and predictions table"""
    
    __tablename__ = "failure_events"
    
    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(String(50), nullable=False, index=True)
    timestamp = Column(DateTime, nullable=False, index=True)
    failure_probability = Column(Float, nullable=False)
    risk_level = Column(String(10), nullable=False)
    actual_failure_occurred = Column(Boolean, default=False)
    actual_failure_time = Column(DateTime, nullable=True)
    sensor_data = Column(JSON, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            "id": self.id,
            "machine_id": self.machine_id,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
            "failure_probability": self.failure_probability,
            "risk_level": self.risk_level,
            "actual_failure_occurred": self.actual_failure_occurred
        }