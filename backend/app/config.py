# backend/app/config.py
import os
from pathlib import Path
from typing import Optional

class Settings:
    """Application settings"""
    
    # Application
    APP_NAME: str = "Industrial Predictive Maintenance"
    DEBUG: bool = True
    SECRET_KEY: str = "your-secret-key-here"
    
    # Database
    DATABASE_URL: str = "sqlite:///./industrial_maintenance.db"
    
    # Paths
    MODELS_PATH: str = "./app/ml_models"
    DATA_PATH: str = "./data"
    
    # WebSocket
    WS_HOST: str = "localhost"
    WS_PORT: int = 8000
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "./logs/app.log"
    
    # ML settings
    LSTM_SEQUENCE_LENGTH: int = 50
    XGBOOST_THRESHOLD: float = 0.5
    
    def get_models_path(self) -> Path:
        path = Path(self.MODELS_PATH)
        path.mkdir(parents=True, exist_ok=True)
        return path
    
    def get_data_path(self) -> Path:
        path = Path(self.DATA_PATH)
        path.mkdir(parents=True, exist_ok=True)
        return path

# Create settings instance
settings = Settings()

# Create directories
Path("logs").mkdir(exist_ok=True)
Path("data/raw").mkdir(parents=True, exist_ok=True)
Path("data/processed").mkdir(parents=True, exist_ok=True)
Path("data/sample_data").mkdir(parents=True, exist_ok=True)
Path("app/ml_models").mkdir(parents=True, exist_ok=True)