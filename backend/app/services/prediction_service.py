"""
Prediction Service - Business logic for failure prediction
"""

import logging
import numpy as np
import pandas as pd
from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta

from app.services.ml_service import MLService
from app.core.database import SessionLocal
from app.models.failure_event import FailureEvent

logger = logging.getLogger(__name__)

class PredictionService:
    """Service for failure prediction business logic"""
    
    def __init__(self, ml_service: MLService):
        self.ml_service = ml_service
        self.risk_thresholds = {
            "LOW": 0.3,
            "MEDIUM": 0.7,
            "HIGH": 1.0
        }
    
    async def predict_with_history(
        self,
        current_features: np.ndarray,
        history_features: List[np.ndarray],
        machine_id: str
    ) -> Dict[str, Any]:
        """Predict failure considering historical trends"""
        
        # Get current prediction
        current_pred = await self.ml_service.predict_failure(current_features)
        
        # Calculate trend
        if len(history_features) >= 3:
            historical_probs = []
            for hist in history_features[-5:]:  # Last 5 readings
                pred = await self.ml_service.predict_failure(hist)
                historical_probs.append(pred["probability"])
            
            trend = self._calculate_trend(historical_probs)
            volatility = np.std(historical_probs) if len(historical_probs) > 1 else 0
        else:
            trend = "STABLE"
            volatility = 0
        
        # Adjust probability based on trend
        adjusted_probability = current_pred["probability"]
        if trend == "INCREASING":
            adjusted_probability = min(1.0, adjusted_probability * 1.2)
        elif trend == "DECREASING":
            adjusted_probability = max(0.0, adjusted_probability * 0.9)
        
        # Determine risk level
        risk_level = self._get_risk_level(adjusted_probability)
        
        # Generate recommendation
        recommendation = self._generate_recommendation(
            adjusted_probability,
            trend,
            volatility,
            machine_id
        )
        
        return {
            "probability": float(adjusted_probability),
            "original_probability": float(current_pred["probability"]),
            "risk_level": risk_level,
            "trend": trend,
            "volatility": float(volatility),
            "recommendation": recommendation,
            "feature_importance": current_pred.get("feature_importance", [])
        }
    
    def _calculate_trend(self, probabilities: List[float]) -> str:
        """Calculate trend from historical probabilities"""
        if len(probabilities) < 2:
            return "STABLE"
        
        # Calculate slope
        x = np.arange(len(probabilities))
        slope = np.polyfit(x, probabilities, 1)[0]
        
        if slope > 0.05:
            return "INCREASING"
        elif slope < -0.05:
            return "DECREASING"
        else:
            return "STABLE"
    
    def _get_risk_level(self, probability: float) -> str:
        """Get risk level based on probability"""
        if probability >= self.risk_thresholds["HIGH"]:
            return "HIGH"
        elif probability >= self.risk_thresholds["MEDIUM"]:
            return "MEDIUM"
        else:
            return "LOW"
    
    def _generate_recommendation(
        self,
        probability: float,
        trend: str,
        volatility: float,
        machine_id: str
    ) -> str:
        """Generate maintenance recommendation"""
        if probability >= 0.7:
            return f"CRITICAL: Immediate maintenance required for machine {machine_id}. Failure probability is {probability:.1%} with {trend} trend."
        elif probability >= 0.5:
            time_frame = "24-48 hours" if trend == "INCREASING" else "48-72 hours"
            return f"URGENT: Schedule maintenance for machine {machine_id} within {time_frame}. Current risk {probability:.1%}."
        elif probability >= 0.3:
            return f"WARNING: Plan preventive maintenance for machine {machine_id} within the next week."
        else:
            return f"NORMAL: Machine {machine_id} operating normally. Continue regular monitoring."
    
    async def get_machine_risk_summary(self, machine_id: str) -> Dict[str, Any]:
        """Get risk summary for a specific machine"""
        db = SessionLocal()
        try:
            # Get recent predictions
            recent_predictions = db.query(FailureEvent).filter(
                FailureEvent.machine_id == machine_id
            ).order_by(FailureEvent.timestamp.desc()).limit(10).all()
            
            if not recent_predictions:
                return {
                    "machine_id": machine_id,
                    "status": "NO_DATA",
                    "message": "No prediction data available"
                }
            
            # Calculate statistics
            probabilities = [p.failure_probability for p in recent_predictions]
            
            return {
                "machine_id": machine_id,
                "status": "ACTIVE",
                "current_risk": probabilities[0] if probabilities else 0,
                "average_risk": float(np.mean(probabilities)),
                "max_risk": float(max(probabilities)),
                "trend": self._calculate_trend(probabilities),
                "total_predictions": len(recent_predictions),
                "high_risk_alerts": sum(1 for p in probabilities if p >= 0.7)
            }
            
        except Exception as e:
            logger.error(f"Risk summary error: {e}")
            return {"machine_id": machine_id, "status": "ERROR", "message": str(e)}
        finally:
            db.close()