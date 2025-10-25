# Docker Setup Guide

This guide will help you run the Job Recommender API in Docker.

## Prerequisites

- Docker Desktop installed ([Download](https://www.docker.com/products/docker-desktop/))
- Docker Compose (included with Docker Desktop)
- `.env` file with your API keys

## Quick Start

### 1. Create Your .env File

Create a `.env` file in the project root with your API keys:

```env
OPENAI_API_KEY=your_openai_api_key_here
FIRECRAWL_API_KEY=your_firecrawl_api_key_here
```

⚠️ **IMPORTANT**: Never commit this file to GitHub! It's already in `.gitignore`.

### 2. Build and Run with Docker Compose

```bash
# Build and start the container
docker-compose up --build

# Or run in detached mode (background)
docker-compose up -d --build
```

The API will be available at: http://localhost:8000

### 3. Test the API

```bash
# In a new terminal
python test_api.py
```

Or visit:
- http://localhost:8000/docs (Swagger UI)
- http://localhost:8000/health (Health check)

### 4. Stop the Container

```bash
# Stop and remove containers
docker-compose down

# Stop, remove containers, and remove volumes
docker-compose down -v
```

## Docker Commands Reference

### Building

```bash
# Build the image
docker-compose build

# Build without cache
docker-compose build --no-cache

# Build specific service
docker-compose build job-recommender-api
```

### Running

```bash
# Start services
docker-compose up

# Start in background
docker-compose up -d

# Start and rebuild
docker-compose up --build

# View logs
docker-compose logs

# Follow logs in real-time
docker-compose logs -f

# View logs for specific service
docker-compose logs -f job-recommender-api
```

### Managing Containers

```bash
# List running containers
docker-compose ps

# Stop services
docker-compose stop

# Start stopped services
docker-compose start

# Restart services
docker-compose restart

# Remove stopped containers
docker-compose down

# Remove containers and volumes
docker-compose down -v
```

### Debugging

```bash
# Execute commands in running container
docker-compose exec job-recommender-api bash

# View container logs
docker-compose logs job-recommender-api

# Check container health
docker-compose ps
```

## Using Docker Without Docker Compose

### Build Image

```bash
docker build -t job-recommender-api .
```

### Run Container

```bash
docker run -d \
  --name job-recommender \
  -p 8000:8000 \
  --env-file .env \
  job-recommender-api
```

### Stop and Remove

```bash
docker stop job-recommender
docker rm job-recommender
```

## Development Mode

For development with live code reloading, the `docker-compose.yml` includes volume mounts:

```yaml
volumes:
  - ./app.py:/app/app.py
  - ./job_agent.py:/app/job_agent.py
```

This allows you to edit code on your host machine and see changes reflected in the container.

**For production**, comment out the volumes section in `docker-compose.yml`.

## Production Deployment

### 1. Create Production docker-compose

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  job-recommender-api:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: job-recommender-api
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - FIRECRAWL_API_KEY=${FIRECRAWL_API_KEY}
    env_file:
      - .env
    restart: always
    networks:
      - job-recommender-network
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

networks:
  job-recommender-network:
    driver: bridge
```

### 2. Run Production

```bash
docker-compose -f docker-compose.prod.yml up -d
```

## Security Best Practices

### ✅ What's Protected

1. **`.env` file**: Excluded in `.gitignore` and `.dockerignore`
2. **Non-root user**: Container runs as `appuser` (UID 1000)
3. **Health checks**: Automatic container health monitoring
4. **Minimal image**: Using `python:3.13-slim` for smaller attack surface

### ⚠️ Important Notes

- Never commit `.env` files
- Never hardcode API keys in Dockerfile
- Always use environment variables for secrets
- Review `.gitignore` and `.dockerignore` regularly

## Troubleshooting

### Container Won't Start

```bash
# Check logs
docker-compose logs job-recommender-api

# Check if port is already in use
netstat -an | findstr :8000
```

### Environment Variables Not Loading

```bash
# Verify .env file exists
dir .env

# Check environment variables in container
docker-compose exec job-recommender-api env | grep API_KEY
```

### Connection Errors

```bash
# Check container is running
docker-compose ps

# Check container health
docker inspect job-recommender-api | grep -A 10 Health
```

### Permission Errors

```bash
# Rebuild without cache
docker-compose build --no-cache

# Check file permissions
docker-compose exec job-recommender-api ls -la /app
```

## File Structure

```
job_recommender/
├── Dockerfile              # Docker image definition
├── docker-compose.yml      # Docker Compose configuration
├── .dockerignore          # Files to exclude from Docker image
├── .gitignore             # Files to exclude from Git
├── .env                   # Environment variables (NOT in Git!)
├── app.py                 # FastAPI application
├── job_agent.py           # Core logic
├── requirements.txt       # Python dependencies
└── DOCKER.md             # This file
```

## Environment Variables

Required environment variables:

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for GPT-4o-mini | Yes |
| `FIRECRAWL_API_KEY` | Firecrawl API key for web scraping | Yes |

## Health Checks

The container includes health checks that ping the `/health` endpoint every 30 seconds.

Check health status:
```bash
docker inspect job-recommender-api | grep -A 5 Health
```

## Resource Limits (Optional)

Add resource limits to `docker-compose.yml`:

```yaml
services:
  job-recommender-api:
    # ... other config ...
    deploy:
      resources:
        limits:
          cpus: '1.0'
          memory: 1G
        reservations:
          cpus: '0.5'
          memory: 512M
```

## Clean Up

Remove all containers, networks, and images:

```bash
# Stop and remove containers
docker-compose down

# Remove unused images
docker image prune -a

# Remove unused volumes
docker volume prune

# Complete cleanup
docker system prune -a --volumes
```

## Next Steps

1. ✅ Build and test locally with Docker
2. ✅ Verify environment variables are working
3. ✅ Test all API endpoints
4. ✅ Review security settings
5. ✅ Deploy to production (cloud provider, VPS, etc.)

For cloud deployment options:
- AWS ECS / Fargate
- Google Cloud Run
- Azure Container Instances
- DigitalOcean App Platform
- Heroku Container Registry

Happy Dockerizing! 🐳

