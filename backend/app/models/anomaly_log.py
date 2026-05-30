"""
Anomaly Detection Log ORM Model
"""

from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, Boolean
from sqlalchemy.sql import func
from app.core.database import Base

class AnomalyLog(Base):
    """Anomaly detection logs table"""
    
    __tablename__ = "anomaly_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(String(50), nullable=False, index=True)
    timestamp = Column(DateTime, nullable=False, index=True)
    anomaly_score = Column(Float, nullable=False)
    severity = Column(String(10), nullable=False)
    affected_sensors = Column(String(200), nullable=True)
    sensor_data = Column(JSON, nullable=True)
    is_resolved = Column(Boolean, default=False)
    resolved_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            "id": self.id,
            "machine_id": self.machine_id,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
            "anomaly_score": self.anomaly_score,
            "severity": self.severity,
            "affected_sensors": self.affected_sensors.split(",") if self.affected_sensors else [],
            "is_resolved": self.is_resolved
        }