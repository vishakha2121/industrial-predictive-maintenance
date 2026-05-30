#!/usr/bin/env python3
"""
Train All ML Models at Once
Trains XGBoost, LSTM, Prophet, and Isolation Forest models
"""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.training.generate_sample_data import generate_sample_data
from app.training.train_xgboost import train_xgboost_model
from app.training.train_lstm import train_lstm_model
from app.training.train_prophet import train_prophet_model
from app.training.train_anomaly import train_anomaly_model

# Colors for output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'

def print_header(text):
    print(f"\n{Colors.HEADER}{'='*60}{Colors.END}")
    print(f"{Colors.HEADER}{text:^60}{Colors.END}")
    print(f"{Colors.HEADER}{'='*60}{Colors.END}\n")

def print_success(text):
    print(f"{Colors.GREEN}✓ {text}{Colors.END}")

def print_error(text):
    print(f"{Colors.RED}✗ {text}{Colors.END}")

def print_info(text):
    print(f"{Colors.BLUE}ℹ {text}{Colors.END}")

def main():
    print_header("Industrial Predictive Maintenance - Model Training")
    
    results = {}
    
    # Step 1: Generate sample data
    print_info("Step 1: Generating sample data...")
    try:
        df = generate_sample_data(num_machines=3, days=7, save=True)
        print_success(f"Generated {len(df)} sensor readings")
        results['data_generation'] = True
    except Exception as e:
        print_error(f"Data generation failed: {e}")
        results['data_generation'] = False
    
    # Step 2: Train XGBoost
    print_info("Step 2: Training XGBoost model...")
    try:
        xgboost_model = train_xgboost_model()
        if xgboost_model:
            print_success("XGBoost model trained successfully")
            results['xgboost'] = True
        else:
            print_error("XGBoost training failed")
            results['xgboost'] = False
    except Exception as e:
        print_error(f"XGBoost training error: {e}")
        results['xgboost'] = False
    
    # Step 3: Train Isolation Forest
    print_info("Step 3: Training Isolation Forest model...")
    try:
        anomaly_model = train_anomaly_model()
        if anomaly_model:
            print_success("Isolation Forest model trained successfully")
            results['isolation_forest'] = True
        else:
            print_error("Isolation Forest training failed")
            results['isolation_forest'] = False
    except Exception as e:
        print_error(f"Isolation Forest training error: {e}")
        results['isolation_forest'] = False
    
    # Step 4: Train Prophet (optional)
    print_info("Step 4: Training Prophet model (optional)...")
    try:
        prophet_model = train_prophet_model()
        if prophet_model:
            print_success("Prophet model trained successfully")
            results['prophet'] = True
        else:
            print_info("Prophet training skipped (insufficient data)")
            results['prophet'] = False
    except Exception as e:
        print_error(f"Prophet training error: {e}")
        results['prophet'] = False
    
    # Step 5: Train LSTM (optional - requires TensorFlow)
    print_info("Step 5: Training LSTM model (optional - requires TensorFlow)...")
    try:
        lstm_model = train_lstm_model()
        if lstm_model:
            print_success("LSTM model trained successfully")
            results['lstm'] = True
        else:
            print_info("LSTM training skipped (TensorFlow not available or insufficient data)")
            results['lstm'] = False
    except ImportError:
        print_info("TensorFlow not installed. Skipping LSTM training.")
        results['lstm'] = False
    except Exception as e:
        print_error(f"LSTM training error: {e}")
        results['lstm'] = False
    
    # Summary
    print_header("Training Summary")
    
    total_models = len(results)
    successful = sum(1 for v in results.values() if v)
    
    for model, status in results.items():
        status_str = f"{Colors.GREEN}SUCCESS{Colors.END}" if status else f"{Colors.RED}FAILED{Colors.END}"
        print(f"  {model.replace('_', ' ').title()}: {status_str}")
    
    print(f"\n{Colors.HEADER}{'='*60}{Colors.END}")
    print(f"Total: {successful}/{total_models} models trained successfully")
    
    if successful == 0:
        print_error("No models were trained. Please check your data and dependencies.")
    elif successful < total_models:
        print_warning("Some models failed to train. Check logs for details.")
    else:
        print_success("All models trained successfully! You can now start the backend.")
    
    print(f"{Colors.HEADER}{'='*60}{Colors.END}\n")

if __name__ == "__main__":
    main()