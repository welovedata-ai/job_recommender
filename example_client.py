"""
Example client script for the Job Recommender API
This demonstrates how to make requests to the API
"""

import requests
import json

# API endpoint
# Change this to test against Railway production or local
API_URL = "https://jobrecommender-production-bf57.up.railway.app"  # Railway production
# API_URL = "http://localhost:8000"  # Local development

# Example resume (dummy data for demonstration)
example_resume = """
Sarah Johnson
Data Analyst & Business Intelligence Specialist
Email: sarah.johnson@example.com

Profile:
Results-driven Data Analyst with 5 years of experience in business intelligence,
data visualisation, and statistical analysis. Proven ability to transform complex
data into actionable insights.

Technical Skills:
- Python, SQL, R
- Data Cleaning, Data Mining, Data Visualisation
- Machine Learning
- Power BI, Tableau
- Statistical Analysis
- Excel (Advanced)

Experience:
- Led BI initiatives improving reporting efficiency by 40%
- Developed dashboards for executive decision-making
- Implemented automated data pipelines

Education:
- MSc Data Science, University of London
- BSc Mathematics, University of Bristol
"""


def test_health():
    """Test the health endpoint"""
    response = requests.get(f"{API_URL}/health")
    print("Health Check:", response.json())
    print()


def search_jobs(resume: str, jobs_url: str = None, num_jobs: int = 5, num_recommendations: int = 3):
    """
    Search for jobs using the API
    
    Args:
        resume: Candidate's resume text
        jobs_url: Optional custom jobs page URL
        num_jobs: Number of job links to extract (default: 5)
        num_recommendations: Number of top jobs to recommend (default: 3)
    """
    payload = {
        "resume": resume,
        "num_jobs": num_jobs,
        "num_recommendations": num_recommendations
    }
    
    # Add jobs_url if provided
    if jobs_url:
        payload["jobs_page_url"] = jobs_url
    
    print(f"Searching for {num_jobs} jobs and getting top {num_recommendations} recommendations...")
    print()
    
    response = requests.post(
        f"{API_URL}/search-jobs",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        results = response.json()
        
        print(f"✓ Found {len(results['apply_links'])} job links")
        print(f"✓ Extracted {len(results['extracted_data'])} job details")
        print(f"✓ Generated {len(results['recommended_jobs'])} recommendations")
        print()
        
        if results['errors']:
            print("⚠ Errors encountered:")
            for error in results['errors']:
                print(f"  - {error}")
            print()
        
        print("=" * 60)
        print("RECOMMENDED JOBS")
        print("=" * 60)
        for i, job in enumerate(results['recommended_jobs'], 1):
            print(f"\n{i}. {job.get('job_title', 'N/A')}")
            print(f"   Compensation: {job.get('compensation', 'Not specified')}")
            print(f"   Apply: {job.get('apply_link', 'N/A')}")
        
        return results
    else:
        print(f"Error: {response.status_code}")
        print(response.json())
        return None


if __name__ == "__main__":
    print("=" * 60)
    print("JOB RECOMMENDER API - CLIENT EXAMPLE")
    print("=" * 60)
    print()
    
    # Test health endpoint
    try:
        test_health()
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to API")
        print("   Make sure the API is running: python app.py")
        exit(1)
    
    # Search for jobs with default settings
    print("Example 1: Using default Google Careers URL")
    print("-" * 60)
    results = search_jobs(
        resume=example_resume,
        num_jobs=5,
        num_recommendations=3
    )
    
    # Example with custom parameters
    # print("\nExample 2: Custom parameters")
    # print("-" * 60)
    # results = search_jobs(
    #     resume=example_resume,
    #     jobs_url="https://www.example.com/careers",
    #     num_jobs=10,
    #     num_recommendations=5
    # )

