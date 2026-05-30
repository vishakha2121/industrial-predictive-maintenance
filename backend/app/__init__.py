"""
Industrial Predictive Maintenance System
Backend Application Package
"""

__version__ = "1.0.0"
__author__ = "Your Name"

from app.config import settings
from app.core.database import engine, Base

# Initialize database tables
def init_database():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)

__all__ = ["settings", "init_database", "engine", "Base"]