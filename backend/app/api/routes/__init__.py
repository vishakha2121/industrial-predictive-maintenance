"""
Routes package initialization
"""

from app.api.routes import (
    prediction,
    rul,
    anomaly,
    dashboard,
    upload,
    simulation
)

__all__ = [
    "prediction",
    "rul",
    "anomaly",
    "dashboard", 
    "upload",
    "simulation"
]