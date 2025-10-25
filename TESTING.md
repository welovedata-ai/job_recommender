# Testing the Job Recommender API

This guide shows you how to test your Job Recommender API.

## Prerequisites

1. Make sure all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure your `.env` file has valid API keys:
   ```env
   OPENAI_API_KEY=your_key_here
   FIRECRAWL_API_KEY=your_key_here
   ```

## Step 1: Start the API Server

Open a terminal and run:

```bash
python app.py
```

You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

The API is now running at `http://localhost:8000`

## Step 2: Test the API

### Option A: Using Python Test Script (Recommended)

Open a **new terminal** (keep the API running) and run:

```bash
python test_api.py
```

This will:
- ✅ Send a POST request with sample resume data
- ✅ Request 5 job listings
- ✅ Get top 3 recommendations
- ✅ Print formatted results

**Expected Output:**
```
======================================================================
TESTING JOB RECOMMENDER API
======================================================================

📤 Sending request to: http://localhost:8000/search-jobs
   - Number of jobs to search: 5
   - Number of recommendations: 3

✅ SUCCESS - Status Code: 200

======================================================================
RESULTS SUMMARY
======================================================================
📋 Apply Links Found: 5
📊 Job Details Extracted: 5
⭐ Recommended Jobs: 3
...
```

### Option B: Using cURL (Windows)

```bash
test_curl.bat
```

### Option C: Using cURL (Linux/Mac)

```bash
chmod +x test_curl.sh
./test_curl.sh
```

### Option D: Manual cURL Command

```bash
curl -X POST "http://localhost:8000/search-jobs" \
  -H "Content-Type: application/json" \
  -d "{\"resume\": \"Data Scientist with Python and ML experience\", \"num_jobs\": 5, \"num_recommendations\": 3}"
```

## Testing Different Scenarios

### Test with More Jobs

Edit `test_api.py` and change:
```python
payload = {
    "resume": sample_resume,
    "num_jobs": 10,  # Change from 5 to 10
    "num_recommendations": 5  # Change from 3 to 5
}
```

### Test with Custom Jobs URL

Edit `test_api.py` and add:
```python
payload = {
    "resume": sample_resume,
    "jobs_page_url": "https://example.com/careers",
    "num_jobs": 5,
    "num_recommendations": 3
}
```

### Test with Your Own Resume

Edit `test_api.py` and replace `sample_resume` with your actual resume text.

## API Documentation

While the server is running, visit:
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

You can test the API directly from the browser using these interfaces!

## Common Issues

### Connection Error
```
❌ CONNECTION ERROR
Could not connect to the API.
```
**Solution**: Make sure `python app.py` is running in another terminal.

### Timeout Error
```
❌ TIMEOUT ERROR
The request took too long to complete.
```
**Solution**: This is normal for the first request or when processing many jobs. Wait or reduce `num_jobs`.

### API Key Errors
```
Error: Invalid API key
```
**Solution**: Check your `.env` file has valid `OPENAI_API_KEY` and `FIRECRAWL_API_KEY`.

## Quick Test Checklist

- [ ] API server is running (`python app.py`)
- [ ] Can access http://localhost:8000 in browser
- [ ] Health check works: http://localhost:8000/health
- [ ] Test script runs successfully: `python test_api.py`
- [ ] Receives job recommendations in response

## Next Steps

Once testing is successful:
1. Customise the resume data in `test_api.py`
2. Adjust `num_jobs` and `num_recommendations` as needed
3. Try different job board URLs
4. Integrate with your own application

Happy testing! 🎉


