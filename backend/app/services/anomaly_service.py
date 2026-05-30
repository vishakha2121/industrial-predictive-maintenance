"""
Anomaly Service - Anomaly detection business logic
"""

import logging
import numpy as np
import pandas as pd
from typing import Dict, Any, List, Tuple
from datetime import datetime, timedelta
from collections import deque

from app.services.ml_service import MLService

logger = logging.getLogger(__name__)

class AnomalyService:
    """Service for anomaly detection business logic"""
    
    def __init__(self, ml_service: MLService):
        self.ml_service = ml_service
        self.sensor_history: Dict[str, deque] = {}
        self.max_history = 100
        
    async def detect_with_context(
        self,
        sensor_values: np.ndarray,
        machine_id: str,
        sensor_names: List[str] = ["temperature", "vibration", "pressure", "rpm"]
    ) -> Dict[str, Any]:
        """Detect anomalies with historical context"""
        
        # Get base anomaly detection
        anomaly_result = await self.ml_service.detect_anomaly(sensor_values)
        
        # Track history for this machine
        if machine_id not in self.sensor_history:
            self.sensor_history[machine_id] = deque(maxlen=self.max_history)
        
        self.sensor_history[machine_id].append(sensor_values.flatten())
        
        # Check for pattern anomalies (e.g., repeated spikes)
        pattern_anomaly = self._detect_pattern_anomaly(machine_id)
        
        # Check for trend anomalies
        trend_anomaly = self._detect_trend_anomaly(machine_id)
        
        # Combine scores
        combined_score = anomaly_result["anomaly_score"]
        if pattern_anomaly:
            combined_score = min(1.0, combined_score * 1.3)
        if trend_anomaly:
            combined_score = min(1.0, combined_score * 1.2)
        
        is_anomaly = combined_score > 0.6
        
        # Identify specific anomalous sensors
        anomalous_sensors = self._identify_anomalous_sensors(
            sensor_values.flatten(),
            machine_id,
            sensor_names
        )
        
        # Determine severity
        if combined_score > 0.8:
            severity = "CRITICAL"
            alert = "Critical anomaly detected! Immediate action required."
        elif combined_score > 0.6:
            severity = "HIGH"
            alert = "Significant anomaly detected. Investigate immediately."
        elif combined_score > 0.4:
            severity = "MEDIUM"
            alert = "Minor anomaly detected. Monitor closely."
        else:
            severity = "LOW"
            alert = "Normal operation with slight deviation."
        
        # Generate diagnostic message
        if anomalous_sensors:
            alert += f" Affected sensors: {', '.join(anomalous_sensors)}"
        
        return {
            "is_anomaly": is_anomaly,
            "anomaly_score": float(combined_score),
            "severity": severity,
            "alert_message": alert,
            "affected_sensors": anomalous_sensors,
            "pattern_anomaly_detected": pattern_anomaly,
            "trend_anomaly_detected": trend_anomaly,
            "recommended_action": self._get_remediation_action(severity, anomalous_sensors)
        }
    
    def _detect_pattern_anomaly(self, machine_id: str) -> bool:
        """Detect repeating pattern anomalies"""
        if machine_id not in self.sensor_history:
            return False
        
        history = list(self.sensor_history[machine_id])
        if len(history) < 10:
            return False
        
        # Check for repeating spikes (every N readings)
        recent = np.array(history[-10:])
        differences = np.diff(recent, axis=0)
        
        # Look for cyclic patterns
        if len(differences) >= 4:
            # Check if differences repeat
            first_diff = differences[0]
            for i in range(1, min(4, len(differences))):
                if np.allclose(differences[i], first_diff, atol=0.1):
                    return True
        
        return False
    
    def _detect_trend_anomaly(self, machine_id: str) -> bool:
        """Detect abnormal trends"""
        if machine_id not in self.sensor_history:
            return False
        
        history = list(self.sensor_history[machine_id])
        if len(history) < 20:
            return False
        
        # Check for consistent increasing/decreasing trend
        recent_means = [np.mean(h) for h in history[-20:]]
        
        # Calculate trend using linear regression
        x = np.arange(len(recent_means))
        slope = np.polyfit(x, recent_means, 1)[0]
        
        # If slope is consistently positive or negative
        return abs(slope) > 0.5  # Threshold for significant trend
    
    def _identify_anomalous_sensors(
        self,
        current_values: np.ndarray,
        machine_id: str,
        sensor_names: List[str]
    ) -> List[str]:
        """Identify which specific sensors are anomalous"""
        if machine_id not in self.sensor_history or len(self.sensor_history[machine_id]) < 10:
            # Use z-score method
            if len(current_values) > 0:
                threshold = 2.0
                z_scores = np.abs((current_values - np.mean(current_values)) / (np.std(current_values) + 1e-6))
                anomalous_indices = np.where(z_scores > threshold)[0]
                return [sensor_names[i] for i in anomalous_indices if i < len(sensor_names)]
            return []
        
        # Use historical baseline
        history = np.array(list(self.sensor_history[machine_id])[-20:])
        means = np.mean(history, axis=0)
        stds = np.std(history, axis=0) + 1e-6
        
        z_scores = np.abs((current_values - means) / stds)
        anomalous_indices = np.where(z_scores > 2.5)[0]
        
        return [sensor_names[i] for i in anomalous_indices if i < len(sensor_names)]
    
    def _get_remediation_action(self, severity: str, affected_sensors: List[str]) -> str:
        """Get recommended remediation action"""
        if severity == "CRITICAL":
            return "Immediately inspect and potentially replace affected components. Shut down machine if necessary."
        elif severity == "HIGH":
            return "Schedule urgent inspection for affected sensors. Prepare maintenance team."
        elif severity == "MEDIUM":
            return "Monitor affected sensors closely. Plan diagnostic check within 24 hours."
        else:
            return "Continue normal monitoring. No immediate action required."