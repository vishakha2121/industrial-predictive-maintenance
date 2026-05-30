"""
Sensor Data ORM Model
"""

from sqlalchemy import Column, Integer, Float, String, DateTime, Index, Boolean
from sqlalchemy.sql import func
from app.core.database import Base

class SensorData(Base):
    """Sensor readings table"""
    
    __tablename__ = "sensor_data"
    
    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(String(50), nullable=False, index=True)
    timestamp = Column(DateTime, nullable=False, index=True)
    temperature = Column(Float, nullable=False)
    vibration = Column(Float, nullable=False)
    pressure = Column(Float, nullable=False)
    rpm = Column(Float, nullable=False)
    status = Column(String(20), default="NORMAL")
    is_anomaly = Column(Boolean, default=False)
    created_at = Column(DateTime, server_default=func.now())
    
    # Indexes for faster queries
    __table_args__ = (
        Index('idx_machine_timestamp', 'machine_id', 'timestamp'),
        Index('idx_timestamp', 'timestamp'),
    )
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            "id": self.id,
            "machine_id": self.machine_id,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
            "temperature": self.temperature,
            "vibration": self.vibration,
            "pressure": self.pressure,
            "rpm": self.rpm,
            "status": self.status,
            "is_anomaly": self.is_anomaly
        }