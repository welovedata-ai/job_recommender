@echo off
REM Quick setup script for Job Recommender API (Windows)

echo ========================================================================
echo Job Recommender API - Setup Script
echo ========================================================================
echo.

REM Check if .env exists
if exist .env (
    echo [OK] .env file found
) else (
    echo [WARNING] .env file not found!
    echo.
    echo Please create a .env file with your API keys:
    echo.
    echo OPENAI_API_KEY=your_openai_api_key_here
    echo FIRECRAWL_API_KEY=your_firecrawl_api_key_here
    echo.
    pause
    exit /b 1
)

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker is not installed or not in PATH
    echo Please install Docker Desktop from: https://www.docker.com/products/docker-desktop/
    pause
    exit /b 1
) else (
    echo [OK] Docker is installed
)

REM Check if Docker Compose is available
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker Compose is not installed or not in PATH
    pause
    exit /b 1
) else (
    echo [OK] Docker Compose is installed
)

echo.
echo ========================================================================
echo Building Docker image...
echo ========================================================================
docker-compose build

if errorlevel 1 (
    echo.
    echo [ERROR] Docker build failed!
    pause
    exit /b 1
)

echo.
echo ========================================================================
echo Starting containers...
echo ========================================================================
docker-compose up -d

if errorlevel 1 (
    echo.
    echo [ERROR] Failed to start containers!
    pause
    exit /b 1
)

echo.
echo ========================================================================
echo Waiting for API to be ready...
echo ========================================================================
timeout /t 5 /nobreak >nul

echo.
echo ========================================================================
echo Setup Complete!
echo ========================================================================
echo.
echo API is running at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo Health Check: http://localhost:8000/health
echo.
echo To view logs:
echo   docker-compose logs -f
echo.
echo To stop:
echo   docker-compose down
echo.
echo To run tests:
echo   python test_api.py
echo.
pause

