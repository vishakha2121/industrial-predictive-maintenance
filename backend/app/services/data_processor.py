"""
Data Processor - Data cleaning and feature engineering
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime, timedelta
import logging
from scipy import stats

logger = logging.getLogger(__name__)

class DataProcessor:
    """Service for processing and cleaning sensor data"""
    
    def __init__(self):
        self.sensor_ranges = {
            "temperature": (0, 200),
            "vibration": (0, 10),
            "pressure": (0, 200),
            "rpm": (0, 10000)
        }
    
    def process_batch(self, df: pd.DataFrame) -> pd.DataFrame:
        """Process a batch of sensor data"""
        
        # Make a copy
        df = df.copy()
        
        # Convert timestamp to datetime
        if 'timestamp' in df.columns:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        # Handle missing values
        df = self._handle_missing_values(df)
        
        # Remove outliers
        df = self._remove_outliers(df)
        
        # Add derived features
        df = self._add_derived_features(df)
        
        # Normalize numerical columns
        df = self._normalize_features(df)
        
        return df
    
    def process_single_reading(self, reading: Dict[str, Any]) -> Dict[str, Any]:
        """Process a single sensor reading"""
        
        processed = reading.copy()
        
        # Validate ranges
        for sensor in self.sensor_ranges:
            if sensor in processed:
                min_val, max_val = self.sensor_ranges[sensor]
                processed[sensor] = max(min_val, min(max_val, processed[sensor]))
        
        # Add derived features
        if all(k in processed for k in ['temperature', 'vibration', 'pressure']):
            processed['health_index'] = self._calculate_health_index(
                processed['temperature'],
                processed['vibration'],
                processed['pressure']
            )
        
        return processed
    
    def _handle_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """Handle missing values in the dataset"""
        
        # Forward fill for time series
        df = df.ffill()
        
        # Backward fill for remaining
        df = df.bfill()
        
        # Fill any remaining with median
        for col in df.select_dtypes(include=[np.number]).columns:
            df[col] = df[col].fillna(df[col].median())
        
        return df
    
    def _remove_outliers(self, df: pd.DataFrame, threshold: float = 3) -> pd.DataFrame:
        """Remove outliers using Z-score method"""
        
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        
        for col in numeric_cols:
            z_scores = np.abs(stats.zscore(df[col].fillna(df[col].median())))
            df.loc[z_scores > threshold, col] = df[col].median()
        
        return df
    
    def _add_derived_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add derived features for better predictions"""
        
        # Rate of change
        for col in ['temperature', 'vibration', 'pressure', 'rpm']:
            if col in df.columns:
                df[f'{col}_delta'] = df[col].diff()
        
        # Rolling statistics
        for col in ['temperature', 'vibration', 'pressure', 'rpm']:
            if col in df.columns:
                df[f'{col}_rolling_mean_5'] = df[col].rolling(window=5, min_periods=1).mean()
                df[f'{col}_rolling_std_5'] = df[col].rolling(window=5, min_periods=1).std()
        
        # Health index
        if all(c in df.columns for c in ['temperature', 'vibration', 'pressure']):
            df['health_index'] = df.apply(
                lambda row: self._calculate_health_index(
                    row['temperature'],
                    row['vibration'],
                    row['pressure']
                ),
                axis=1
            )
        
        return df
    
    def _normalize_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Normalize features to 0-1 range"""
        
        for col, (min_val, max_val) in self.sensor_ranges.items():
            if col in df.columns:
                df[f'{col}_normalized'] = (df[col] - min_val) / (max_val - min_val)
                df[f'{col}_normalized'] = df[f'{col}_normalized'].clip(0, 1)
        
        return df
    
    def _calculate_health_index(self, temperature: float, vibration: float, pressure: float) -> float:
        """Calculate overall health index (0-1, higher is better)"""
        
        # Normalize each parameter (assuming typical healthy ranges)
        temp_score = max(0, 1 - abs(temperature - 75) / 50)
        vib_score = max(0, 1 - vibration / 5)
        press_score = max(0, 1 - abs(pressure - 101.3) / 20)
        
        # Weighted average
        health = (temp_score * 0.3 + vib_score * 0.4 + press_score * 0.3)
        
        return min(1, max(0, health))
    
    def calculate_statistics(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Calculate statistical summary of the data"""
        
        stats_dict = {
            "total_rows": len(df),
            "time_range": {}
        }
        
        if 'timestamp' in df.columns and len(df) > 0:
            stats_dict["time_range"]["start"] = df['timestamp'].min().isoformat() if pd.notna(df['timestamp'].min()) else None
            stats_dict["time_range"]["end"] = df['timestamp'].max().isoformat() if pd.notna(df['timestamp'].max()) else None
        
        for col in ['temperature', 'vibration', 'pressure', 'rpm']:
            if col in df.columns:
                stats_dict[col] = {
                    "mean": float(df[col].mean()),
                    "std": float(df[col].std()),
                    "min": float(df[col].min()),
                    "max": float(df[col].max()),
                    "median": float(df[col].median())
                }
        
        return stats_dict