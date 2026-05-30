"""
IoT Simulation Routes - Generate realistic sensor data
"""

from fastapi import APIRouter, HTTPException, Depends, WebSocket, WebSocketDisconnect
from typing import List, Dict, Any
from datetime import datetime, timedelta
import asyncio
import random
import json
import logging
import pandas as pd
import numpy as np
from enum import Enum

from app.dependencies import get_db, get_ml_service
from app.core.database import SessionLocal
from app.core.websocket_manager import websocket_manager
from app.services.simulation_service import SimulationService
from app.models.sensor_data import SensorData

router = APIRouter()
logger = logging.getLogger(__name__)

# Global simulation state
active_simulations = {}
simulation_tasks = {}

class SimulationStatus(str, Enum):
    RUNNING = "running"
    STOPPED = "stopped"
    PAUSED = "paused"

@router.post(
    "/simulation/start",
    summary="Start IoT simulation",
    description="Start generating simulated sensor data"
)
async def start_simulation(
    machine_id: str,
    interval_seconds: float = 1.0,
    duration_minutes: int = 60,
    db: SessionLocal = Depends(get_db)
):
    """
    Start a simulation for a specific machine
    
    - **machine_id**: ID of the machine to simulate
    - **interval_seconds**: Time between sensor readings
    - **duration_minutes**: Total simulation duration (0 = indefinite)
    """
    try:
        if machine_id in active_simulations and active_simulations[machine_id]["status"] == SimulationStatus.RUNNING:
            raise HTTPException(status_code=400, detail=f"Simulation for machine {machine_id} is already running")
        
        # Create simulation service
        simulation_service = SimulationService(machine_id=machine_id)
        
        # Store simulation state
        active_simulations[machine_id] = {
            "status": SimulationStatus.RUNNING,
            "start_time": datetime.now(),
            "interval": interval_seconds,
            "duration": duration_minutes,
            "service": simulation_service,
            "data_count": 0
        }
        
        # Start background task
        task = asyncio.create_task(
            run_simulation_loop(
                machine_id,
                interval_seconds,
                duration_minutes,
                simulation_service,
                db
            )
        )
        simulation_tasks[machine_id] = task
        
        return {
            "message": f"Simulation started for machine {machine_id}",
            "machine_id": machine_id,
            "interval_seconds": interval_seconds,
            "duration_minutes": duration_minutes if duration_minutes > 0 else "indefinite",
            "start_time": datetime.now().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Start simulation error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to start simulation: {str(e)}")

@router.post(
    "/simulation/stop",
    summary="Stop IoT simulation",
    description="Stop running simulation for a machine"
)
async def stop_simulation(machine_id: str):
    """Stop simulation for a specific machine"""
    try:
        if machine_id not in active_simulations:
            raise HTTPException(status_code=404, detail=f"No simulation found for machine {machine_id}")
        
        # Update status
        active_simulations[machine_id]["status"] = SimulationStatus.STOPPED
        
        # Cancel task
        if machine_id in simulation_tasks:
            simulation_tasks[machine_id].cancel()
            del simulation_tasks[machine_id]
        
        # Remove from active simulations
        simulation_info = active_simulations.pop(machine_id)
        
        return {
            "message": f"Simulation stopped for machine {machine_id}",
            "total_readings_generated": simulation_info["data_count"],
            "duration_seconds": (datetime.now() - simulation_info["start_time"]).total_seconds()
        }
        
    except Exception as e:
        logger.error(f"Stop simulation error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to stop simulation: {str(e)}")

@router.get(
    "/simulation/status/{machine_id}",
    summary="Get simulation status",
    description="Get current status of simulation"
)
async def get_simulation_status(machine_id: str):
    """Get simulation status for a machine"""
    if machine_id in active_simulations:
        sim = active_simulations[machine_id]
        return {
            "machine_id": machine_id,
            "status": sim["status"],
            "start_time": sim["start_time"].isoformat(),
            "running_duration_seconds": (datetime.now() - sim["start_time"]).total_seconds(),
            "readings_generated": sim["data_count"],
            "interval_seconds": sim["interval"]
        }
    else:
        return {
            "machine_id": machine_id,
            "status": "NOT_RUNNING",
            "readings_generated": 0
        }

@router.get(
    "/simulation/all",
    summary="Get all simulations",
    description="Get status of all active simulations"
)
async def get_all_simulations():
    """Get all active simulations"""
    simulations = []
    for machine_id, sim in active_simulations.items():
        simulations.append({
            "machine_id": machine_id,
            "status": sim["status"],
            "start_time": sim["start_time"].isoformat(),
            "readings_generated": sim["data_count"]
        })
    
    return {
        "active_simulations": len(simulations),
        "simulations": simulations
    }

@router.post(
    "/simulation/generate-batch",
    summary="Generate batch of simulated data",
    description="Generate a batch of simulated sensor readings"
)
async def generate_batch(
    machine_id: str,
    num_readings: int = 100,
    save_to_db: bool = False,
    db: SessionLocal = Depends(get_db)
):
    """Generate a batch of simulated sensor readings"""
    try:
        simulation_service = SimulationService(machine_id=machine_id)
        readings = []
        
        for i in range(num_readings):
            reading = simulation_service.generate_sensor_reading()
            reading["timestamp"] = datetime.now() + timedelta(seconds=i)
            reading["simulated_cycle"] = i
            readings.append(reading)
            
            if save_to_db:
                # Save to database
                sensor_record = SensorData(
                    machine_id=machine_id,
                    timestamp=reading["timestamp"],
                    temperature=reading["temperature"],
                    vibration=reading["vibration"],
                    pressure=reading["pressure"],
                    rpm=reading["rpm"],
                    status="SIMULATED"
                )
                db.add(sensor_record)
        
        if save_to_db:
            db.commit()
        
        return {
            "machine_id": machine_id,
            "total_generated": num_readings,
            "readings": readings[:10],  # Return first 10 only
            "sample_reading": readings[0] if readings else None,
            "data_range": {
                "temperature": [75, 85],
                "vibration": [0.2, 0.8],
                "pressure": [100, 105],
                "rpm": [1400, 1600]
            }
        }
        
    except Exception as e:
        logger.error(f"Batch generation error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to generate batch: {str(e)}")

@router.websocket("/ws/simulation/{machine_id}")
async def websocket_simulation(websocket: WebSocket, machine_id: str):
    """WebSocket endpoint for real-time simulation streaming"""
    await websocket_manager.connect(websocket, f"simulation_{machine_id}")
    
    try:
        simulation_service = SimulationService(machine_id=machine_id)
        
        while True:
            # Generate sensor reading
            reading = simulation_service.generate_sensor_reading()
            reading["timestamp"] = datetime.now().isoformat()
            
            # Send via WebSocket
            await websocket.send_json({
                "type": "sensor_reading",
                "machine_id": machine_id,
                "data": reading
            })
            
            # Wait for next reading
            await asyncio.sleep(1)
            
    except WebSocketDisconnect:
        websocket_manager.disconnect(f"simulation_{machine_id}")
        logger.info(f"Simulation WebSocket disconnected for {machine_id}")
    except Exception as e:
        logger.error(f"WebSocket simulation error: {str(e)}")

async def run_simulation_loop(
    machine_id: str,
    interval: float,
    duration: int,
    simulation_service: SimulationService,
    db: SessionLocal
):
    """Background task to run simulation loop"""
    start_time = datetime.now()
    
    try:
        while (
            machine_id in active_simulations and
            active_simulations[machine_id]["status"] == SimulationStatus.RUNNING
        ):
            # Check duration
            if duration > 0:
                elapsed = (datetime.now() - start_time).total_seconds() / 60
                if elapsed >= duration:
                    logger.info(f"Simulation duration completed for {machine_id}")
                    break
            
            # Generate sensor reading
            reading = simulation_service.generate_sensor_reading()
            reading["timestamp"] = datetime.now()
            
            # Save to database
            try:
                sensor_record = SensorData(
                    machine_id=machine_id,
                    timestamp=reading["timestamp"],
                    temperature=reading["temperature"],
                    vibration=reading["vibration"],
                    pressure=reading["pressure"],
                    rpm=reading["rpm"],
                    status="SIMULATED"
                )
                db.add(sensor_record)
                db.commit()
                
                # Update count
                active_simulations[machine_id]["data_count"] += 1
                
                # Broadcast via WebSocket
                await websocket_manager.broadcast({
                    "type": "simulation_data",
                    "machine_id": machine_id,
                    "reading": {
                        "timestamp": reading["timestamp"].isoformat(),
                        "temperature": reading["temperature"],
                        "vibration": reading["vibration"],
                        "pressure": reading["pressure"],
                        "rpm": reading["rpm"]
                    }
                })
                
            except Exception as e:
                logger.error(f"Database save error: {str(e)}")
                db.rollback()
            
            # Wait for next interval
            await asyncio.sleep(interval)
            
    except asyncio.CancelledError:
        logger.info(f"Simulation task cancelled for {machine_id}")
    except Exception as e:
        logger.error(f"Simulation loop error for {machine_id}: {str(e)}")
    finally:
        if machine_id in active_simulations:
            active_simulations[machine_id]["status"] = SimulationStatus.STOPPED
            del active_simulations[machine_id]
        db.close()