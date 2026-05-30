"""
Machine Information ORM Model
"""

from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean
from sqlalchemy.sql import func
from app.core.database import Base

class Machine(Base):
    """Machine information table"""
    
    __tablename__ = "machines"
    
    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(100), nullable=False)
    model = Column(String(50))
    manufacturer = Column(String(100))
    installation_date = Column(DateTime)
    last_maintenance = Column(DateTime)
    next_maintenance_due = Column(DateTime)
    total_operating_hours = Column(Float, default=0)
    status = Column(String(20), default="ACTIVE")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            "machine_id": self.machine_id,
            "name": self.name,
            "model": self.model,
            "manufacturer": self.manufacturer,
            "installation_date": self.installation_date.isoformat() if self.installation_date else None,
            "last_maintenance": self.last_maintenance.isoformat() if self.last_maintenance else None,
            "total_operating_hours": self.total_operating_hours,
            "status": self.status,
            "is_active": self.is_active
        }