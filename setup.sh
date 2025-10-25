#!/bin/bash
# Quick setup script for Job Recommender API (Linux/Mac)

set -e  # Exit on error

echo "========================================================================"
echo "Job Recommender API - Setup Script"
echo "========================================================================"
echo ""

# Check if .env exists
if [ -f .env ]; then
    echo "[OK] .env file found"
else
    echo "[WARNING] .env file not found!"
    echo ""
    echo "Please create a .env file with your API keys:"
    echo ""
    echo "OPENAI_API_KEY=your_openai_api_key_here"
    echo "FIRECRAWL_API_KEY=your_firecrawl_api_key_here"
    echo ""
    exit 1
fi

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "[ERROR] Docker is not installed"
    echo "Please install Docker from: https://www.docker.com/products/docker-desktop/"
    exit 1
else
    echo "[OK] Docker is installed"
fi

# Check if Docker Compose is available
if ! command -v docker-compose &> /dev/null; then
    echo "[ERROR] Docker Compose is not installed"
    exit 1
else
    echo "[OK] Docker Compose is installed"
fi

echo ""
echo "========================================================================"
echo "Building Docker image..."
echo "========================================================================"
docker-compose build

echo ""
echo "========================================================================"
echo "Starting containers..."
echo "========================================================================"
docker-compose up -d

echo ""
echo "========================================================================"
echo "Waiting for API to be ready..."
echo "========================================================================"
sleep 5

echo ""
echo "========================================================================"
echo "Setup Complete!"
echo "========================================================================"
echo ""
echo "API is running at: http://localhost:8000"
echo "API Documentation: http://localhost:8000/docs"
echo "Health Check: http://localhost:8000/health"
echo ""
echo "To view logs:"
echo "  docker-compose logs -f"
echo ""
echo "To stop:"
echo "  docker-compose down"
echo ""
echo "To run tests:"
echo "  python test_api.py"
echo ""

