#!/bin/bash

# Start Frontend Server Script
# Industrial Predictive Maintenance System

echo "========================================="
echo "  Industrial Predictive Maintenance"
echo "  Starting Frontend Server..."
echo "========================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo -e "${RED}Error: Node.js is not installed${NC}"
    echo "Please install Node.js from https://nodejs.org/"
    exit 1
fi

# Check if npm is installed
if ! command -v npm &> /dev/null; then
    echo -e "${RED}Error: npm is not installed${NC}"
    exit 1
fi

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo -e "${YELLOW}Installing dependencies...${NC}"
    npm install
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}Creating .env file...${NC}"
    echo "VITE_API_URL=http://localhost:8000/api/v1" > .env
    echo "VITE_WS_URL=ws://localhost:8000/ws" >> .env
fi

# Start the development server
echo -e "${GREEN}Starting Vite development server...${NC}"
echo -e "${GREEN}Frontend will run at: http://localhost:3000${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo "========================================="

npm run dev