"""
Train XGBoost model for failure prediction
"""

import pandas as pd
import numpy as np
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, roc_auc_score
import joblib
from pathlib import Path

def train_xgboost_model(data_path: str = None):
    """
    Train XGBoost model for failure prediction
    
    Args:
        data_path: Path to CSV file with training data
    """
    
    if data_path is None:
        data_path = Path("data/sample_data/sensor_data.csv")
    
    # Load data
    if not Path(data_path).exists():
        print(f"Data file not found: {data_path}")
        print("Run generate_sample_data.py first")
        return None
    
    df = pd.read_csv(data_path)
    
    # Prepare features
    feature_cols = ['temperature', 'vibration', 'pressure', 'rpm']
    X = df[feature_cols].values
    
    # Target: failure_soon (1 if health_score < 30, else 0)
    y = (df['health_score'] < 30).astype(int)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model = XGBClassifier(
        n_estimators=100,
        max_depth=5,
        learning_rate=0.1,
        random_state=42,
        use_label_encoder=False,
        eval_metric='logloss'
    )
    
    model.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test_scaled)
    y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
    
    print("Model Performance:")
    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(f"Precision: {precision_score(y_test, y_pred):.4f}")
    print(f"Recall: {recall_score(y_test, y_pred):.4f}")
    print(f"ROC-AUC: {roc_auc_score(y_test, y_pred_proba):.4f}")
    
    # Save model and scaler
    models_dir = Path("app/ml_models")
    models_dir.mkdir(parents=True, exist_ok=True)
    
    joblib.dump(model, models_dir / "xgboost_failure.pkl")
    joblib.dump(scaler, models_dir / "scaler.pkl")
    joblib.dump(feature_cols, models_dir / "feature_columns.pkl")
    
    print(f"Model saved to {models_dir / 'xgboost_failure.pkl'}")
    print(f"Scaler saved to {models_dir / 'scaler.pkl'}")
    
    return model

if __name__ == "__main__":
    train_xgboost_model()