# Industrial Predictive Maintenance System

## 🏭 Overview

An end-to-end predictive maintenance system for industrial equipment using machine learning. Predicts machine failures, estimates remaining useful life (RUL), and detects anomalies in real-time sensor data.

## ✨ Features

- **Failure Prediction**: Predict machine failures before they occur using XGBoost
- **RUL Estimation**: Estimate remaining operational hours using LSTM neural networks
- **Anomaly Detection**: Detect abnormal sensor patterns using Isolation Forest
- **Real-time Monitoring**: Live sensor data streaming via WebSockets
- **IoT Simulation**: Generate synthetic sensor data for testing
- **Beautiful Dashboard**: Interactive charts and real-time metrics

## 🛠️ Tech Stack

### Backend
- FastAPI - Python web framework
- SQLAlchemy - ORM for database
- SQLite/PostgreSQL - Database
- WebSockets - Real-time communication
- Redis - Caching (optional)

### Machine Learning
- XGBoost - Failure prediction
- LSTM (TensorFlow) - RUL estimation
- Prophet - Time series forecasting
- Isolation Forest - Anomaly detection

### Frontend
- React 18 - UI framework
- Vite - Build tool
- Tailwind CSS - Styling
- Recharts - Data visualization
- WebSocket - Real-time updates

## 📋 Prerequisites

- Python 3.10+
- Node.js 18+
- pip (Python package manager)
- npm or yarn

## 🚀 Quick Start

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/industrial-predictive-maintenance.git
cd industrial-predictive-maintenance