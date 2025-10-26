"""
Simple test script for the Job Recommender API
Tests the /search-jobs endpoint with sample data
"""

import requests
import json

# API endpoint
# Change this to test against Railway production or local
API_URL = "https://jobrecommender-production-bf57.up.railway.app"  # Railway production
# API_URL = "http://localhost:8000"  # Local development

# Sample resume data
sample_resume = """
John Smith
Senior Data Scientist
Email: john.smith@email.com

Profile:
Experienced Data Scientist with 8 years in machine learning, data analytics, and AI.
Proven track record in developing predictive models and delivering data-driven solutions.

Technical Skills:
- Python, SQL, R
- Machine Learning & Deep Learning
- Data Visualisation (Power BI, Tableau)
- Cloud Computing (AWS, Azure)
- Statistical Analysis
- Natural Language Processing
- Computer Vision

Experience:
- Led ML team of 5 engineers
- Developed recommendation systems
- Implemented automated data pipelines
- Published 3 research papers in AI

Education:
- MSc Computer Science, University of Oxford
- BSc Mathematics, Imperial College London
"""


def test_job_recommendations():
    """Test the job recommendations endpoint"""
    
    print("=" * 70)
    print("TESTING JOB RECOMMENDER API")
    print("=" * 70)
    print()
    
    # Request payload
    payload = {
        "resume": sample_resume,
        "num_jobs": 5,
        "num_recommendations": 3
    }
    
    print("📤 Sending request to:", f"{API_URL}/search-jobs")
    print(f"   - Number of jobs to search: {payload['num_jobs']}")
    print(f"   - Number of recommendations: {payload['num_recommendations']}")
    print()
    
    try:
        # Make the API request
        response = requests.post(
            f"{API_URL}/search-jobs",
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=300  # 5 minute timeout for long-running requests
        )
        
        # Check response status
        if response.status_code == 200:
            print("✅ SUCCESS - Status Code:", response.status_code)
            print()
            
            # Parse response
            results = response.json()
            
            # Print summary
            print("=" * 70)
            print("RESULTS SUMMARY")
            print("=" * 70)
            print(f"📋 Apply Links Found: {len(results['apply_links'])}")
            print(f"📊 Job Details Extracted: {len(results['extracted_data'])}")
            print(f"⭐ Recommended Jobs: {len(results['recommended_jobs'])}")
            
            if results['errors']:
                print(f"⚠️  Errors: {len(results['errors'])}")
            
            print()
            
            # Print apply links
            if results['apply_links']:
                print("=" * 70)
                print("APPLY LINKS")
                print("=" * 70)
                for i, link in enumerate(results['apply_links'], 1):
                    print(f"{i}. {link}")
                print()
            
            # Print recommended jobs
            if results['recommended_jobs']:
                print("=" * 70)
                print("TOP RECOMMENDED JOBS")
                print("=" * 70)
                for i, job in enumerate(results['recommended_jobs'], 1):
                    print(f"\n{i}. {job.get('job_title', 'N/A')}")
                    print(f"   💰 Compensation: {job.get('compensation', 'Not specified')}")
                    print(f"   🔗 Apply Link: {job.get('apply_link', 'N/A')}")
                print()
            
            # Print extracted data (optional, can be verbose)
            if results['extracted_data']:
                print("=" * 70)
                print("EXTRACTED JOB DETAILS")
                print("=" * 70)
                for i, job in enumerate(results['extracted_data'], 1):
                    print(f"\nJob {i}:")
                    print(f"  Title: {job.get('job_title', 'N/A')}")
                    print(f"  Division: {job.get('sub_division_of_organization', 'N/A')}")
                    print(f"  Location: {job.get('location', 'N/A')}")
                    print(f"  Compensation: {job.get('compensation', 'N/A')}")
                    print(f"  Key Skills: {', '.join(job.get('key_skills', []))}")
                print()
            
            # Print errors if any
            if results['errors']:
                print("=" * 70)
                print("ERRORS")
                print("=" * 70)
                for error in results['errors']:
                    print(f"❌ {error}")
                print()
            
            # Print raw JSON response (optional)
            print("=" * 70)
            print("RAW JSON RESPONSE")
            print("=" * 70)
            print(json.dumps(results, indent=2))
            print()
            
        else:
            print(f"❌ ERROR - Status Code: {response.status_code}")
            print()
            print("Response:")
            print(json.dumps(response.json(), indent=2))
            
    except requests.exceptions.ConnectionError:
        print("❌ CONNECTION ERROR")
        print()
        print("Could not connect to the API.")
        print("Make sure the API server is running:")
        print("  python app.py")
        print()
        
    except requests.exceptions.Timeout:
        print("❌ TIMEOUT ERROR")
        print()
        print("The request took too long to complete.")
        print("This can happen when processing many jobs.")
        print()
        
    except Exception as e:
        print(f"❌ UNEXPECTED ERROR: {str(e)}")
        print()


if __name__ == "__main__":
    test_job_recommendations()
    
    print("=" * 70)
    print("TEST COMPLETE")
    print("=" * 70)

