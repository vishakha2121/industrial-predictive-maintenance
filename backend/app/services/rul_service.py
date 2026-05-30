"""
RUL Service - Remaining Useful Life estimation logic
"""

import logging
import numpy as np
import pandas as pd
from typing import Dict, Any, List, Tuple
from datetime import datetime, timedelta

from app.services.ml_service import MLService

logger = logging.getLogger(__name__)

class RULService:
    """Service for RUL estimation business logic"""
    
    def __init__(self, ml_service: MLService):
        self.ml_service = ml_service
        
    async def estimate_with_uncertainty(
        self,
        features: np.ndarray,
        historical_features: List[np.ndarray],
        machine_type: str = "standard"
    ) -> Dict[str, Any]:
        """Estimate RUL with uncertainty quantification"""
        
        # Get base RUL estimation
        rul_estimate = await self.ml_service.estimate_rul(features)
        
        # Calculate uncertainty based on historical data quality
        if len(historical_features) < 10:
            uncertainty_factor = 0.3  # High uncertainty with little data
        else:
            # Calculate prediction stability
            predictions = []
            for hist in historical_features[-10:]:
                pred = await self.ml_service.estimate_rul(hist.reshape(1, -1))
                predictions.append(pred)
            
            prediction_std = np.std(predictions)
            uncertainty_factor = min(0.4, prediction_std / rul_estimate) if rul_estimate > 0 else 0.2
        
        # Calculate confidence interval
        confidence_lower = max(0, rul_estimate * (1 - uncertainty_factor * 2))
        confidence_upper = rul_estimate * (1 + uncertainty_factor * 2)
        
        # Determine urgency based on RUL and trend
        if len(historical_features) >= 5:
            # Calculate degradation rate
            recent_ruls = []
            for hist in historical_features[-5:]:
                rul = await self.ml_service.estimate_rul(hist.reshape(1, -1))
                recent_ruls.append(rul)
            
            degradation_rate = (recent_ruls[0] - recent_ruls[-1]) / 5 if len(recent_ruls) >= 2 else 0
            accelerated = degradation_rate > 10  # Losing more than 10 hours per cycle
        else:
            degradation_rate = 0
            accelerated = False
        
        # Determine maintenance urgency
        if rul_estimate <= 10:
            urgency = "CRITICAL"
            action = "Immediate shutdown and maintenance required!"
        elif rul_estimate <= 50:
            urgency = "HIGH"
            action = "Schedule maintenance within 24-48 hours"
            if accelerated:
                action += " (Degradation rate is accelerating!)"
        elif rul_estimate <= 100:
            urgency = "MEDIUM"
            action = "Plan maintenance for next week"
        else:
            urgency = "LOW"
            action = "Normal operation, continue monitoring"
        
        return {
            "estimated_rul": float(rul_estimate),
            "confidence_lower": float(confidence_lower),
            "confidence_upper": float(confidence_upper),
            "confidence_level": 0.95,
            "uncertainty_factor": float(uncertainty_factor),
            "degradation_rate": float(degradation_rate),
            "accelerated_degradation": accelerated,
            "maintenance_urgency": urgency,
            "recommended_action": action,
            "data_quality": "GOOD" if len(historical_features) > 20 else "FAIR" if len(historical_features) > 10 else "POOR"
        }
    
    async def forecast_rul_trajectory(
        self,
        features: np.ndarray,
        horizon: int = 100
    ) -> Dict[str, Any]:
        """Forecast RUL trajectory over time"""
        
        # Simple trajectory forecast using degradation model
        current_rul = await self.ml_service.estimate_rul(features)
        
        # Simulate degradation over time
        time_points = list(range(0, horizon + 1, 10))
        rul_values = []
        confidence_intervals = []
        
        for t in time_points:
            # Exponential degradation model
            degradation_factor = np.exp(-t / (current_rul * 0.8))
            projected_rul = current_rul - t * (current_rul / (current_rul * 0.8))
            projected_rul = max(0, projected_rul)
            
            # Add uncertainty that grows with time
            uncertainty = projected_rul * 0.1 * (t / max(1, current_rul))
            
            rul_values.append(float(projected_rul))
            confidence_intervals.append({
                "lower": max(0, projected_rul - uncertainty),
                "upper": projected_rul + uncertainty
            })
        
        # Find predicted failure point
        failure_point = None
        for i, rul in enumerate(rul_values):
            if rul <= 0:
                failure_point = time_points[i]
                break
        
        return {
            "current_rul": current_rul,
            "forecast_horizon": horizon,
            "time_points": time_points,
            "rul_forecast": rul_values,
            "confidence_intervals": confidence_intervals,
            "predicted_failure_point": failure_point if failure_point else horizon + 100,
            "model_used": "DEGRADATION_MODEL"
        }