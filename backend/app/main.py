"""
FastAPI Main Application Entry Point
Industrial Predictive Maintenance System
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from contextlib import asynccontextmanager
import logging
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from app.config import settings
from app.core.database import engine, Base
from app.core.websocket_manager import websocket_manager
from app.api.routes import (
    prediction, rul, anomaly, dashboard, 
    upload, simulation
)
from app.utils.logger import setup_logging

# Setup logging
setup_logging()

# Get logger
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events
    """
    # Startup
    logger.info("Starting Industrial Predictive Maintenance System...")
    
    # Create database tables
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created successfully")
    except Exception as e:
        logger.error(f"Database creation error: {e}")
    
    # Initialize ML models
    try:
        from app.services.ml_service import MLService
        ml_service = MLService()
        ml_service.load_all_models()
        logger.info("ML models loaded successfully")
        app.state.ml_service = ml_service
    except Exception as e:
        logger.warning(f"ML models not loaded yet: {e}")
    
    logger.info(f"Application started on {settings.APP_NAME}")
    
    yield
    
    # Shutdown
    logger.info("Shutting down application...")
    await websocket_manager.close_all_connections()
    logger.info("Application shutdown complete")

# Create FastAPI app
app = FastAPI(
    title="Industrial Predictive Maintenance API",
    description="""
    ## Industrial Predictive Maintenance System
    
    This API provides predictive maintenance capabilities for industrial equipment:
    
    - **Failure Prediction**: Predict machine failures before they occur
    - **Remaining Useful Life (RUL)**: Estimate remaining operational time
    - **Anomaly Detection**: Detect abnormal sensor readings
    - **Real-time Monitoring**: Live sensor data streaming via WebSockets
    - **IoT Integration**: Upload and process IoT sensor data
    
    ## Models Used
    - LSTM for RUL estimation
    - XGBoost for failure classification
    - Prophet for time series forecasting
    - Isolation Forest for anomaly detection
    """,
    version="1.0.0",
    contact={
        "name": "Support Team",
        "email": "support@predictivemaintenance.com"
    },
    lifespan=lifespan
)

# Add middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["*"]  # In production, specify actual hosts
)

# Include routers
app.include_router(prediction.router, prefix="/api/v1", tags=["Prediction"])
app.include_router(rul.router, prefix="/api/v1", tags=["RUL"])
app.include_router(anomaly.router, prefix="/api/v1", tags=["Anomaly"])
app.include_router(dashboard.router, prefix="/api/v1", tags=["Dashboard"])
app.include_router(upload.router, prefix="/api/v1", tags=["Upload"])
app.include_router(simulation.router, prefix="/api/v1", tags=["Simulation"])

# WebSocket endpoint for real-time data
@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    """WebSocket endpoint for real-time sensor data streaming"""
    await websocket_manager.connect(websocket, client_id)
    try:
        while True:
            data = await websocket.receive_text()
            await websocket_manager.broadcast(f"Client {client_id}: {data}")
    except WebSocketDisconnect:
        websocket_manager.disconnect(client_id)
        await websocket_manager.broadcast(f"Client {client_id} disconnected")

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Industrial Predictive Maintenance System API",
        "version": "1.0.0",
        "docs_url": "/docs",
        "redoc_url": "/redoc",
        "endpoints": {
            "prediction": "/api/v1/predict",
            "rul": "/api/v1/rul",
            "anomaly": "/api/v1/anomaly",
            "dashboard": "/api/v1/dashboard",
            "upload": "/api/v1/upload",
            "simulation": "/api/v1/simulation"
        }
    }

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring"""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": "1.0.0"
    }