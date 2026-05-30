
# Deployment Guide

## Local Development Deployment

### Backend

```bash
# Clone repository
git clone <your-repo>
cd industrial-predictive-maintenance/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration

# Initialize database
python -c "from app.core.database import init_db; init_db()"

# Train models (first time only)
python scripts/train_all_models.py

# Run backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000