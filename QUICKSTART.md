# Quick Start Guide

Get your Job Recommender API up and running in 5 minutes!

## 🚀 Three Ways to Run

### Option 1: Docker (Recommended) 🐳

**Fastest and most reliable way to run the application.**

```bash
# 1. Create .env file with your API keys
echo OPENAI_API_KEY=your_key_here > .env
echo FIRECRAWL_API_KEY=your_key_here >> .env

# 2. Run setup script (Windows)
setup.bat

# Or for Linux/Mac
chmod +x setup.sh
./setup.sh
```

That's it! API runs at http://localhost:8000

### Option 2: Docker Compose (Manual)

```bash
# 1. Ensure .env file exists
# 2. Build and run
docker-compose up --build

# Or run in background
docker-compose up -d --build
```

### Option 3: Local Python

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create .env file
# 3. Run the API
python app.py
```

## 📋 Prerequisites

### For Docker:
- ✅ Docker Desktop installed
- ✅ `.env` file with API keys

### For Local Python:
- ✅ Python 3.13+
- ✅ `.env` file with API keys

## 🔑 Creating .env File

Create a file named `.env` in the project root:

```env
OPENAI_API_KEY=sk-your_openai_api_key_here
FIRECRAWL_API_KEY=fc-your_firecrawl_api_key_here
```

**Get your API keys:**
- OpenAI: https://platform.openai.com/api-keys
- Firecrawl: https://firecrawl.dev

## ✅ Verify Installation

### 1. Check Health Endpoint

Visit http://localhost:8000/health in your browser or:

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status": "healthy"}
```

### 2. View API Documentation

Open in browser:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 3. Run Test Script

```bash
python test_api.py
```

You should see job recommendations printed in the terminal.

## 📝 Your First API Call

### Using cURL

```bash
curl -X POST "http://localhost:8000/search-jobs" \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "Data Scientist with 5 years experience in Python and Machine Learning",
    "num_jobs": 5,
    "num_recommendations": 3
  }'
```

### Using Python

```python
import requests

response = requests.post(
    "http://localhost:8000/search-jobs",
    json={
        "resume": "Your resume text here...",
        "num_jobs": 5,
        "num_recommendations": 3
    }
)

print(response.json()["recommended_jobs"])
```

### Using the Test Script

```bash
# Edit test_api.py to customize the resume
# Then run:
python test_api.py
```

## 🎯 What You Get

The API returns:

1. **Apply Links**: Direct URLs to job applications
2. **Extracted Data**: Structured job information (title, skills, location, compensation)
3. **Recommended Jobs**: Top matches ranked by AI

Example response:
```json
{
  "apply_links": ["https://..."],
  "extracted_data": [
    {
      "job_title": "Senior Data Scientist",
      "compensation": "£80,000 - £100,000",
      "location": "London, UK",
      "key_skills": ["Python", "ML"],
      "apply_link": "https://..."
    }
  ],
  "recommended_jobs": [
    {
      "job_title": "Senior Data Scientist",
      "compensation": "£80,000 - £100,000",
      "apply_link": "https://..."
    }
  ],
  "errors": []
}
```

## 🛠️ Common Commands

### Docker Commands

```bash
# Start
docker-compose up -d

# Stop
docker-compose down

# View logs
docker-compose logs -f

# Restart
docker-compose restart

# Rebuild
docker-compose up --build
```

### Testing

```bash
# Run test script
python test_api.py

# Run with cURL (Windows)
test_curl.bat

# Run with cURL (Linux/Mac)
./test_curl.sh
```

## 📚 Next Steps

1. ✅ **Customize** - Edit resume in `test_api.py`
2. ✅ **Configure** - Adjust `num_jobs` and `num_recommendations`
3. ✅ **Integrate** - Use the API in your applications
4. ✅ **Deploy** - Push to cloud (AWS, Azure, GCP, etc.)
5. ✅ **Share** - Push to GitHub (see `GITHUB_SETUP.md`)

## 📖 Full Documentation

- **Docker Setup**: See `DOCKER.md`
- **GitHub Setup**: See `GITHUB_SETUP.md`
- **API Documentation**: See `README.md`
- **Testing Guide**: See `TESTING.md`

## 🆘 Troubleshooting

### Port Already in Use

```bash
# Windows
netstat -ano | findstr :8000

# Linux/Mac
lsof -i :8000
```

### Docker Not Starting

```bash
# Check Docker is running
docker ps

# View container logs
docker-compose logs
```

### API Key Errors

- Verify `.env` file exists
- Check keys are valid
- Ensure no extra spaces or quotes

### Connection Errors

- Make sure API is running: `docker-compose ps`
- Check http://localhost:8000/health
- Review logs: `docker-compose logs`

## 💡 Tips

- Use `docker-compose logs -f` to watch real-time logs
- The first API call may take longer (cold start)
- Increase `num_jobs` for more results (max 20)
- Save time by using Docker instead of local Python
- Visit `/docs` for interactive API testing

## 🎉 Success!

If you see job recommendations, you're all set! 

Happy job hunting! 🚀

---

**Need Help?**
- Check the full README.md
- Review DOCKER.md for Docker issues
- See TESTING.md for testing help

