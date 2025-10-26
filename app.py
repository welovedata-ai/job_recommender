from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional
import uvicorn

from job_agent import find_jobs

app = FastAPI(
    title="Job Recommender API",
    description="AI-powered job recommendation system that analyses resumes and matches them with suitable job opportunities",
    version="1.0.0"
)

# Add CORS middleware to allow requests from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class JobSearchRequest(BaseModel):
    """Request model for job search"""
    resume: str = Field(..., description="The candidate's resume text")
    jobs_page_url: Optional[str] = Field(
        default="https://www.google.com/about/careers/applications/jobs/results",
        description="URL of the jobs page to scrape"
    )
    num_jobs: Optional[int] = Field(
        default=5,
        ge=1,
        le=20,
        description="Number of job links to extract (1-20)"
    )
    num_recommendations: Optional[int] = Field(
        default=3,
        ge=1,
        le=10,
        description="Number of top jobs to recommend (1-10)"
    )


class JobSearchResponse(BaseModel):
    """Response model for job search"""
    apply_links: list[str]
    extracted_data: list[dict]
    recommended_jobs: list[dict]
    errors: list[str]


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Job Recommender API",
        "version": "1.0.0",
        "endpoints": {
            "POST /search-jobs": "Search and recommend jobs based on resume",
            "GET /health": "Health check endpoint"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.get("/debug/env-check")
async def env_check():
    """Debug endpoint to check if environment variables are set (remove in production)"""
    import os
    return {
        "openai_key_set": bool(os.getenv("OPENAI_API_KEY")),
        "openai_key_length": len(os.getenv("OPENAI_API_KEY", "")) if os.getenv("OPENAI_API_KEY") else 0,
        "firecrawl_key_set": bool(os.getenv("FIRECRAWL_API_KEY")),
        "firecrawl_key_length": len(os.getenv("FIRECRAWL_API_KEY", "")) if os.getenv("FIRECRAWL_API_KEY") else 0
    }


@app.post("/search-jobs", response_model=JobSearchResponse)
async def search_jobs(request: JobSearchRequest):
    """
    Search and recommend jobs based on a resume.
    
    This endpoint:
    1. Scrapes job listings from the provided URL
    2. Extracts structured job information
    3. Uses AI to match the resume with the best-fitting jobs
    4. Returns recommended jobs with application links
    
    Args:
        request: JobSearchRequest containing resume and search parameters
        
    Returns:
        JobSearchResponse with job recommendations and details
    """
    try:
        results = find_jobs(
            resume=request.resume,
            jobs_page_url=request.jobs_page_url,
            num_jobs=request.num_jobs,
            num_recommendations=request.num_recommendations
        )
        
        return JobSearchResponse(**results)
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while processing your request: {str(e)}"
        )


if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )

