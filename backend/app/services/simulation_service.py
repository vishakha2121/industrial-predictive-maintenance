"""
Simulation Service - Generate realistic IoT sensor data
"""

import numpy as np
import random
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
import logging

logger = logging.getLogger(__name__)

class SimulationService:
    """Service for generating simulated sensor data"""
    
    def __init__(self, machine_id: str = "SIM-001", failure_mode: str = "normal"):
        self.machine_id = machine_id
        self.failure_mode = failure_mode
        self.current_cycle = 0
        self.base_values = {
            "temperature": 75.0,
            "vibration": 0.3,
            "pressure": 101.3,
            "rpm": 1500.0
        }
        self.degradation_rate = 0.0
        self.noise_level = 0.05
        
        # Set degradation based on failure mode
        if failure_mode == "degrading":
            self.degradation_rate = 0.01
        elif failure_mode == "rapid_degradation":
            self.degradation_rate = 0.05
        elif failure_mode == "sporadic":
            self.degradation_rate = 0.005
        else:
            self.degradation_rate = 0.0
    
    def generate_sensor_reading(self) -> Dict[str, Any]:
        """Generate a single sensor reading"""
        
        self.current_cycle += 1
        
        # Apply degradation if in failure mode
        degradation_factor = 1 + (self.degradation_rate * self.current_cycle / 100)
        
        # Generate values with trends and noise
        temperature = self._generate_temperature(degradation_factor)
        vibration = self._generate_vibration(degradation_factor)
        pressure = self._generate_pressure(degradation_factor)
        rpm = self._generate_rpm(degradation_factor)
        
        # Add sporadic anomalies for certain failure modes
        if self.failure_mode == "sporadic" and random.random() < 0.05:
            # Random spike
            spike_sensor = random.choice(['temperature', 'vibration', 'pressure'])
            if spike_sensor == 'temperature':
                temperature += random.uniform(10, 20)
            elif spike_sensor == 'vibration':
                vibration += random.uniform(1, 3)
            else:
                pressure += random.uniform(5, 15)
        
        # Ensure values are within reasonable ranges
        temperature = max(60, min(120, temperature))
        vibration = max(0.1, min(5.0, vibration))
        pressure = max(90, min(110, pressure))
        rpm = max(1000, min(3000, rpm))
        
        # Calculate health score
        health_score = self._calculate_health_score(temperature, vibration, pressure)
        
        return {
            "machine_id": self.machine_id,
            "timestamp": datetime.now(),
            "cycle": self.current_cycle,
            "temperature": round(temperature, 2),
            "vibration": round(vibration, 3),
            "pressure": round(pressure, 2),
            "rpm": round(rpm, 0),
            "health_score": round(health_score, 3),
            "failure_mode": self.failure_mode
        }
    
    def _generate_temperature(self, degradation_factor: float) -> float:
        """Generate temperature with realistic patterns"""
        
        # Base temperature with daily cycle (assuming 24-hour cycle)
        hour_of_day = datetime.now().hour
        daily_cycle = 5 * np.sin(2 * np.pi * hour_of_day / 24)
        
        # Degradation effect
        degradation_effect = 10 * (degradation_factor - 1)
        
        # Random noise
        noise = random.gauss(0, self.noise_level * 10)
        
        return self.base_values["temperature"] + daily_cycle + degradation_effect + noise
    
    def _generate_vibration(self, degradation_factor: float) -> float:
        """Generate vibration with realistic patterns"""
        
        # Vibration increases with degradation
        degradation_effect = 0.5 * (degradation_factor - 1)
        
        # Random noise
        noise = random.gauss(0, self.noise_level * 0.5)
        
        # Occasional spikes
        if random.random() < 0.02:
            spike = random.uniform(0.5, 1.5)
        else:
            spike = 0
        
        return self.base_values["vibration"] + degradation_effect + noise + spike
    
    def _generate_pressure(self, degradation_factor: float) -> float:
        """Generate pressure with realistic patterns"""
        
        # Pressure slightly decreases with degradation
        degradation_effect = -2 * (degradation_factor - 1)
        
        # Random noise
        noise = random.gauss(0, self.noise_level * 2)
        
        return self.base_values["pressure"] + degradation_effect + noise
    
    def _generate_rpm(self, degradation_factor: float) -> float:
        """Generate RPM with realistic patterns"""
        
        # RPM may fluctuate more with degradation
        fluctuation = 50 * (degradation_factor - 1)
        
        # Random variation
        variation = random.gauss(0, 20)
        
        return self.base_values["rpm"] + fluctuation + variation
    
    def _calculate_health_score(self, temperature: float, vibration: float, pressure: float) -> float:
        """Calculate health score (0-1, higher is better)"""
        
        # Temperature score (ideal: 70-80°C)
        if temperature < 70:
            temp_score = max(0, 1 - (70 - temperature) / 20)
        elif temperature > 80:
            temp_score = max(0, 1 - (temperature - 80) / 40)
        else:
            temp_score = 1
        
        # Vibration score (ideal: <0.5)
        vib_score = max(0, 1 - vibration / 5)
        
        # Pressure score (ideal: 100-102)
        if pressure < 100:
            press_score = max(0, 1 - (100 - pressure) / 10)
        elif pressure > 102:
            press_score = max(0, 1 - (pressure - 102) / 20)
        else:
            press_score = 1
        
        # Weighted average
        return (temp_score * 0.3 + vib_score * 0.5 + press_score * 0.2)
    
    def generate_batch(self, count: int) -> List[Dict[str, Any]]:
        """Generate a batch of sensor readings"""
        
        readings = []
        for _ in range(count):
            readings.append(self.generate_sensor_reading())
        
        return readings
    
    def reset(self):
        """Reset the simulation state"""
        self.current_cycle = 0
        logger.info(f"Simulation reset for machine {self.machine_id}")