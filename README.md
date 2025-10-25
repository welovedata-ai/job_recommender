# Job Recommender API

An AI-powered job recommendation system that analyses resumes and matches them with suitable job opportunities using GPT-4o-mini.

## Features

- 🔍 **Job Scraping**: Automatically scrapes job listings from career pages using Firecrawl
- 🤖 **AI-Powered Matching**: Uses GPT-4o-mini to analyse resumes and match with best-fitting jobs
- 🎯 **Smart Recommendations**: Returns top job matches with detailed information
- 🚀 **FastAPI Backend**: RESTful API with automatic documentation
- ⚙️ **Customisable**: Configure number of jobs to search and recommendations to receive

## Project Structure

```
job_recommender/
├── app.py                # FastAPI application (main API server)
├── job_agent.py          # Core job finding logic
├── example_client.py     # Example API client
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (create this)
└── README.md             # This file
```

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
FIRECRAWL_API_KEY=your_firecrawl_api_key_here
```

### 3. Run the API Server

```bash
python app.py
```

The API will start on `http://localhost:8000`

## API Usage

### Endpoints

#### `GET /`
Root endpoint with API information

#### `GET /health`
Health check endpoint

#### `POST /search-jobs`
Search and recommend jobs based on resume

**Request Body:**
```json
{
  "resume": "Your resume text here...",
  "jobs_page_url": "https://www.google.com/about/careers/applications/jobs/results",
  "num_jobs": 5,
  "num_recommendations": 3
}
```

**Parameters:**
- `resume` (required): The candidate's resume text
- `jobs_page_url` (optional): URL of the jobs page to scrape (default: Google Careers)
- `num_jobs` (optional): Number of job links to extract, 1-20 (default: 5)
- `num_recommendations` (optional): Number of top jobs to recommend, 1-10 (default: 3)

**Response:**
```json
{
  "apply_links": ["url1", "url2", ...],
  "extracted_data": [
    {
      "job_title": "Senior Data Scientist",
      "sub_division_of_organization": "Engineering",
      "key_skills": ["Python", "Machine Learning"],
      "compensation": "£80,000 - £100,000",
      "location": "London, UK",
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

### Interactive API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Example Client

Run the included example client:

```bash
python example_client.py
```

Or use cURL:

```bash
curl -X POST "http://localhost:8000/search-jobs" \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "Your resume here...",
    "num_jobs": 5,
    "num_recommendations": 3
  }'
```

### Python Client Example

```python
import requests

response = requests.post(
    "http://localhost:8000/search-jobs",
    json={
        "resume": "Your resume text...",
        "num_jobs": 5,
        "num_recommendations": 3
    }
)

results = response.json()
print(results["recommended_jobs"])
```

## Running Standalone (Without API)

You can also run the job agent directly:

```bash
python job_agent.py
```

This will use the default resume and settings defined in the file.

## Configuration

### Number of Jobs
- Minimum: 1
- Maximum: 20
- Default: 5

### Number of Recommendations
- Minimum: 1
- Maximum: 10
- Default: 3

### Default Jobs URL
```
https://www.google.com/about/careers/applications/jobs/results
```

## Technologies Used

- **FastAPI**: Modern web framework for building APIs
- **OpenAI GPT-4o-mini**: AI model for job matching and analysis
- **Firecrawl**: Web scraping service for extracting job listings
- **Pydantic**: Data validation and settings management
- **Uvicorn**: ASGI server for running the API

## Cost Optimisation

This application has been optimised to use `gpt-4o-mini` instead of more expensive models:
- Significantly lower cost per API call
- Faster response times
- Maintains high-quality job matching and recommendations

## Error Handling

The API includes comprehensive error handling:
- Network errors during scraping
- JSON parsing errors
- OpenAI API errors
- Invalid input validation

All errors are logged and returned in the `errors` array of the response.

## Development

### API Server with Auto-reload

```bash
uvicorn app:app --reload --port 8000
```

### Testing

Test the health endpoint:
```bash
curl http://localhost:8000/health
```

## Notes

- Ensure your OpenAI and Firecrawl API keys are valid and have sufficient credits
- The application respects rate limits of external services
- Large resumes and many jobs may take longer to process
- All colour codes in output are using British English spelling (colour, not color)

## Licence

This project is for educational and personal use.

