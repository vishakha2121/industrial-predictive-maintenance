"""
Gemini API Helper - Generate insights using Google Gemini AI
"""

import logging
from typing import Dict, Any, List, Optional
import json

from app.config import settings

logger = logging.getLogger(__name__)

class GeminiHelper:
    """Helper class for Gemini API integration"""
    
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.model = None
        self.enabled = False
        
        if self.api_key and self.api_key != "your_gemini_api_key_here":
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-pro')
                self.enabled = True
                logger.info("Gemini API initialized successfully")
            except Exception as e:
                logger.warning(f"Failed to initialize Gemini API: {e}")
        else:
            logger.warning("Gemini API key not configured. AI insights disabled.")
    
    async def generate_insights(self, sensor_data: Dict[str, Any]) -> str:
        """Generate insights from sensor data"""
        
        if not self.enabled:
            return "AI insights not available. Configure Gemini API key."
        
        try:
            prompt = f"""
            Analyze this industrial sensor data and provide maintenance insights:
            
            Machine ID: {sensor_data.get('machine_id', 'Unknown')}
            Temperature: {sensor_data.get('temperature', 'N/A')}°C
            Vibration: {sensor_data.get('vibration', 'N/A')} mm/s
            Pressure: {sensor_data.get('pressure', 'N/A')} PSI
            RPM: {sensor_data.get('rpm', 'N/A')}
            Health Score: {sensor_data.get('health_score', 'N/A')}/100
            
            Provide:
            1. Current status assessment
            2. Potential issues to watch for
            3. Recommended action
            4. Expected failure timeline if applicable
            
            Keep response concise (max 150 words).
            """
            
            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            logger.error(f"Gemini insight generation error: {e}")
            return "Unable to generate AI insights at this time."
    
    async def generate_summary(self, predictions: List[Dict[str, Any]]) -> str:
        """Generate summary of multiple predictions"""
        
        if not self.enabled or not predictions:
            return "AI summary not available."
        
        try:
            # Prepare summary data
            avg_prob = sum(p.get('failure_probability', 0) for p in predictions) / len(predictions)
            high_risk = sum(1 for p in predictions if p.get('failure_probability', 0) > 0.7)
            
            prompt = f"""
            Summarize this predictive maintenance report:
            
            Total analyses: {len(predictions)}
            Average failure probability: {avg_prob:.1%}
            High risk machines: {high_risk}
            
            Provide:
            1. Overall risk assessment
            2. Priority actions
            3. Maintenance recommendations
            
            Keep response concise (max 100 words).
            """
            
            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            logger.error(f"Gemini summary generation error: {e}")
            return "Unable to generate AI summary."
    
    async def explain_anomaly(self, anomaly_data: Dict[str, Any]) -> str:
        """Explain detected anomaly in plain English"""
        
        if not self.enabled:
            return "AI anomaly explanation not available."
        
        try:
            prompt = f"""
            Explain this anomaly in industrial equipment:
            
            Affected sensors: {anomaly_data.get('affected_sensors', [])}
            Anomaly score: {anomaly_data.get('anomaly_score', 0)}
            Severity: {anomaly_data.get('severity', 'Unknown')}
            
            Explain:
            1. What this anomaly means
            2. Likely root causes
            3. Recommended investigation steps
            
            Keep response simple and actionable.
            """
            
            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            logger.error(f"Gemini anomaly explanation error: {e}")
            return "Unable to explain anomaly."