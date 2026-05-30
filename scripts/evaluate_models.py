#!/usr/bin/env python3
"""
Evaluate ML Models Performance
Calculates accuracy, precision, recall, and other metrics
"""

import sys
import json
import numpy as np
import pandas as pd
from pathlib import Path
from datetime import datetime
import joblib

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

# Colors for output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'

def load_test_data():
    """Load test data for evaluation"""
    data_path = Path("data/processed/processed_sensor_data.csv")
    if not data_path.exists():
        print(f"{Colors.RED}No test data found. Run training first.{Colors.END}")
        return None
    
    df = pd.read_csv(data_path)
    return df

def evaluate_xgboost():
    """Evaluate XGBoost model"""
    print(f"\n{Colors.BLUE}Evaluating XGBoost Model...{Colors.END}")
    
    model_path = Path("app/ml_models/xgboost_failure.pkl")
    if not model_path.exists():
        print(f"{Colors.YELLOW}Model not found. Train first.{Colors.END}")
        return None
    
    model = joblib.load(model_path)
    df = load_test_data()
    
    if df is None:
        return None
    
    # Prepare test data
    feature_cols = [col for col in df.columns if col not in ['machine_id', 'timestamp', 'failure_risk', 'health_score', 'id']]
    X = df[feature_cols]
    y = (df['health_score'] < 50).astype(int)
    
    # Split data
    from sklearn.model_selection import train_test_split
    _, X_test, _, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Predict
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)[:, 1]
    
    # Calculate metrics
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
    
    metrics = {
        'accuracy': accuracy_score(y_test, y_pred),
        'precision': precision_score(y_test, y_pred, zero_division=0),
        'recall': recall_score(y_test, y_pred, zero_division=0),
        'f1_score': f1_score(y_test, y_pred, zero_division=0),
        'roc_auc': roc_auc_score(y_test, y_pred_proba)
    }
    
    return metrics

def evaluate_isolation_forest():
    """Evaluate Isolation Forest model"""
    print(f"\n{Colors.BLUE}Evaluating Isolation Forest Model...{Colors.END}")
    
    model_path = Path("app/ml_models/isolation_forest.pkl")
    if not model_path.exists():
        print(f"{Colors.YELLOW}Model not found. Train first.{Colors.END}")
        return None
    
    model = joblib.load(model_path)
    df = load_test_data()
    
    if df is None:
        return None
    
    # Prepare data
    sensor_cols = ['temperature', 'vibration', 'pressure', 'rpm']
    X = df[sensor_cols].values
    
    # Predict
    predictions = model.predict(X)
    
    # For evaluation, assume 10% of data are anomalies (based on health score)
    y_true = (df['health_score'] < 30).astype(int)
    y_pred = (predictions == -1).astype(int)
    
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
    
    metrics = {
        'accuracy': accuracy_score(y_true, y_pred),
        'precision': precision_score(y_true, y_pred, zero_division=0),
        'recall': recall_score(y_true, y_pred, zero_division=0),
        'f1_score': f1_score(y_true, y_pred, zero_division=0)
    }
    
    return metrics

def main():
    print(f"{Colors.HEADER}")
    print("=" * 60)
    print("  Model Evaluation Report")
    print("=" * 60)
    print(f"{Colors.END}")
    print(f"Evaluation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    results = {}
    
    # Evaluate XGBoost
    xgboost_metrics = evaluate_xgboost()
    if xgboost_metrics:
        results['XGBoost'] = xgboost_metrics
    
    # Evaluate Isolation Forest
    isolation_metrics = evaluate_isolation_forest()
    if isolation_metrics:
        results['Isolation Forest'] = isolation_metrics
    
    # Print results
    print(f"\n{Colors.HEADER}{'='*60}{Colors.END}")
    print(f"{Colors.GREEN}Evaluation Results{Colors.END}")
    print(f"{Colors.HEADER}{'='*60}{Colors.END}")
    
    for model_name, metrics in results.items():
        print(f"\n{Colors.YELLOW}{model_name}{Colors.END}")
        for metric, value in metrics.items():
            print(f"  {metric.replace('_', ' ').title()}: {value:.4f}")
    
    # Save results to file
    output_file = f"model_evaluation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n{Colors.GREEN}Results saved to: {output_file}{Colors.END}")
    print(f"{Colors.HEADER}{'='*60}{Colors.END}\n")

if __name__ == "__main__":
    main()