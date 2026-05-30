async def predict_failure(self, features: np.ndarray) -> Dict[str, Any]:
    """Predict failure probability using XGBoost or fallback"""
    try:
        if 'xgboost' in self.models and self.models['xgboost'] is not None:
            # Scale features if scaler exists
            if self.scaler:
                features = self.scaler.transform(features)
            
            # Get prediction probability
            probability = float(self.models['xgboost'].predict_proba(features)[0][1])
            
            # Get feature importance
            if hasattr(self.models['xgboost'], 'feature_importances_'):
                importance = self.models['xgboost'].feature_importances_[:4].tolist()
            else:
                importance = [0.25, 0.35, 0.20, 0.20]
            
            return {
                "probability": probability,
                "is_failure_risk": probability > 0.5,
                "feature_importance": importance
            }
        else:
            # Fallback: calculate based on sensor thresholds
            prob = self._calculate_fallback_probability(features)
            return {
                "probability": prob,
                "is_failure_risk": prob > 0.5,
                "feature_importance": [0.3, 0.3, 0.2, 0.2]
            }
            
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        # Return fallback
        prob = self._calculate_fallback_probability(features)
        return {
            "probability": prob,
            "is_failure_risk": prob > 0.5,
            "feature_importance": [0.25, 0.25, 0.25, 0.25]
        }

def _calculate_fallback_probability(self, features: np.ndarray) -> float:
    """Calculate probability based on sensor thresholds"""
    prob = 0.0
    temp = features[0, 0] if features.ndim > 1 else features[0]
    vib = features[0, 1] if features.ndim > 1 else features[1]
    pressure = features[0, 2] if features.ndim > 1 else features[2]
    rpm = features[0, 3] if features.ndim > 1 else features[3]
    
    if temp > 85:
        prob += 0.3
    elif temp > 80:
        prob += 0.2
    elif temp > 75:
        prob += 0.1
    
    if vib > 1.5:
        prob += 0.3
    elif vib > 1.0:
        prob += 0.2
    elif vib > 0.6:
        prob += 0.1
    
    if pressure < 98 or pressure > 104:
        prob += 0.2
    elif pressure < 100 or pressure > 102.5:
        prob += 0.1
    
    if rpm > 2500 or rpm < 1000:
        prob += 0.1
    
    return min(0.95, prob)