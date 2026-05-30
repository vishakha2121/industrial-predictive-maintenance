#!/bin/bash

# Start Backend Server Script
# Industrial Predictive Maintenance System

echo "========================================="
echo "  Industrial Predictive Maintenance"
echo "  Starting Backend Server..."
echo "========================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: Python 3 is not installed${NC}"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}Creating virtual environment...${NC}"
    python3 -m venv venv
fi

# Activate virtual environment
echo -e "${YELLOW}Activating virtual environment...${NC}"
source venv/bin/activate

# Install requirements
echo -e "${YELLOW}Installing requirements...${NC}"
pip install -r requirements.txt

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}Creating .env file from template...${NC}"
    cp .env.example .env 2>/dev/null || echo "DATABASE_URL=sqlite:///./industrial_maintenance.db" > .env
fi

# Create necessary directories
echo -e "${YELLOW}Creating directories...${NC}"
mkdir -p data/raw data/processed data/sample_data logs app/ml_models

# Run database migrations
echo -e "${YELLOW}Running database migrations...${NC}"
cd backend 2>/dev/null || true
python -c "from app.core.database import init_db; init_db()" 2>/dev/null || echo "Database initialization skipped"

# Start the server
echo -e "${GREEN}Starting FastAPI server...${NC}"
echo -e "${GREEN}Server will run at: http://localhost:8000${NC}"
echo -e "${GREEN}API Documentation: http://localhost:8000/docs${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo "========================================="

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000