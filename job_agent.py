import os
import requests
import json
from dotenv import load_dotenv
from openai import OpenAI
from typing import Dict, List, Optional

# ANSI colour codes
class Colors:
    CYAN = '\033[96m'
    YELLOW = '\033[93m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

# Load environment variables
load_dotenv()

# Initialize the FirecrawlApp with your API key
firecrawl_api_key = os.getenv("FIRECRAWL_API_KEY")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def find_jobs(
    resume: str,
    jobs_page_url: str = "https://www.google.com/about/careers/applications/jobs/results",
    num_jobs: int = 5,
    num_recommendations: int = 3
) -> Dict:
    """
    Find and recommend jobs based on a resume.
    
    Args:
        resume: The candidate's resume text
        jobs_page_url: URL of the jobs page to scrape
        num_jobs: Number of job links to extract
        num_recommendations: Number of top jobs to recommend
        
    Returns:
        Dictionary containing apply_links, extracted_data, and recommended_jobs
    """
    results = {
        "apply_links": [],
        "extracted_data": [],
        "recommended_jobs": [],
        "errors": []
    }
    
    # First, scrape the jobs page using Firecrawl
    html_content = ""
    try:
        response = requests.post(
            "https://api.firecrawl.dev/v1/scrape",
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {firecrawl_api_key}"
            },
            json={
                "url": jobs_page_url,
                "formats": ["markdown"]
            }
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                html_content = result['data']['markdown']
                print(f"{Colors.GREEN}Successfully scraped the jobs page{Colors.RESET}")
            else:
                error_msg = f"Failed to scrape the jobs page: {result.get('message', 'Unknown error')}"
                print(f"{Colors.RED}{error_msg}{Colors.RESET}")
                results["errors"].append(error_msg)
        else:
            error_msg = f"Error {response.status_code}: {response.text}"
            print(f"{Colors.RED}{error_msg}{Colors.RESET}")
            results["errors"].append(error_msg)
    except requests.RequestException as e:
        error_msg = f"An error occurred while scraping: {str(e)}"
        print(f"{Colors.RED}{error_msg}{Colors.RESET}")
        results["errors"].append(error_msg)
    except json.JSONDecodeError as e:
        error_msg = f"Error decoding JSON response: {str(e)}"
        print(f"{Colors.RED}{error_msg}{Colors.RESET}")
        results["errors"].append(error_msg)
    except Exception as e:
        error_msg = f"An unexpected error occurred while scraping: {str(e)}"
        print(f"{Colors.RED}{error_msg}{Colors.RESET}")
        results["errors"].append(error_msg)

    # Extract apply links from the scraped HTML using gpt-4o-mini
    apply_links = []
    if html_content:
        try:
            prompt = f"""
            Extract up to {num_jobs} job application links from the given markdown content.
            Return the result as a JSON object with a single key 'apply_links' containing an array of strings (the links).
            The output should be a valid JSON object, with no additional text.
            Do not include any JSON markdown formatting or code block indicators.
            Provide only the raw JSON object as the response.

            Example of the expected format:
            {{"apply_links": ["https://example.com/job1", "https://example.com/job2", ...]}}

            Markdown content:
            {html_content[:100000]}
            """
            
            completion = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            if completion.choices:
                response_content = completion.choices[0].message.content.strip()
                print(response_content)
                
                # Remove markdown code blocks if present
                if response_content.startswith("```"):
                    lines = response_content.split('\n')
                    lines = lines[1:]  # Remove first line (```json or ```)
                    if lines[-1].strip() == "```":
                        lines = lines[:-1]  # Remove last line if it's ```
                    response_content = '\n'.join(lines).strip()
                
                result = json.loads(response_content)
                apply_links = result['apply_links']
                results["apply_links"] = apply_links
                print(f"{Colors.GREEN}Successfully extracted {len(apply_links)} apply links{Colors.RESET}")
            else:
                error_msg = "No apply links extracted"
                print(f"{Colors.RED}{error_msg}{Colors.RESET}")
                results["errors"].append(error_msg)
        except json.JSONDecodeError as e:
            error_msg = f"Error decoding JSON from OpenAI response: {str(e)}"
            print(f"{Colors.RED}{error_msg}{Colors.RESET}")
            results["errors"].append(error_msg)
        except KeyError as e:
            error_msg = f"Expected key not found in OpenAI response: {str(e)}"
            print(f"{Colors.RED}{error_msg}{Colors.RESET}")
            results["errors"].append(error_msg)
        except Exception as e:
            error_msg = f"An unexpected error occurred during extraction: {str(e)}"
            print(f"{Colors.RED}{error_msg}{Colors.RESET}")
            results["errors"].append(error_msg)
    else:
        error_msg = "No HTML content to process"
        print(f"{Colors.RED}{error_msg}{Colors.RESET}")
        results["errors"].append(error_msg)

    # Initialize a list to store the extracted data
    extracted_data = []
    
    # Print the apply links
    print(f"{Colors.CYAN}Apply links:{Colors.RESET}")
    for link in apply_links:
        print(f"{Colors.YELLOW}{link}{Colors.RESET}")
    
    # Process each apply link
    for index, link in enumerate(apply_links):
        try:
            response = requests.post(
                "https://api.firecrawl.dev/v1/scrape",
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {firecrawl_api_key}"
                },
                json={
                    "url": link,
                    "formats": ["extract"],
                    "actions": [{
                        "type": "click",
                        "selector": "#job-overview"
                    }],
                    "extract": {
                        "schema": {
                            "type": "object",
                            "properties": {
                                "job_title": {"type": "string"},
                                "sub_division_of_organization": {"type": "string"},
                                "key_skills": {"type": "array", "items": {"type": "string"}},
                                "compensation": {"type": "string"},
                                "location": {"type": "string"},
                                "apply_link": {"type": "string"}
                            },
                            "required": ["job_title", "sub_division_of_organization", "key_skills", "compensation", "location", "apply_link"]
                        }
                    }
                }
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    extracted_data.append(result['data']['extract'])
                    print(f"{Colors.GREEN}Data extracted for job {index}{Colors.RESET}")
        except Exception as e:
            print(f"{Colors.RED}Error extracting job {index}: {str(e)}{Colors.RESET}")
    
    results["extracted_data"] = extracted_data
    
    # Print the extracted data
    print(f"{Colors.CYAN}Extracted data:{Colors.RESET}")
    for job in extracted_data:
        print(json.dumps(job, indent=2))
        print(f"{Colors.MAGENTA}{'-' * 50}{Colors.RESET}")
    
    # Use gpt-4o-mini to choose which jobs should be applied to based on the resume
    if extracted_data:
        try:
            prompt = f"""
Please analyse the resume and job listings, and return a JSON list of the top {num_recommendations} roles that best fit the candidate's experience and skills. Include only the job title, compensation, and apply link for each recommended role. The output should be a valid JSON array of objects in the following format, with no additional text:

[
  {{
    "job_title": "Job Title",
    "compensation": "Compensation (if available, otherwise empty string)",
    "apply_link": "Application URL"
  }},
  ...
]

Based on the following resume:
{resume}

And the following job listings:
{json.dumps(extracted_data, indent=2)}
"""

            completion = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            # Parse the response and handle markdown code blocks
            response_content = completion.choices[0].message.content.strip()
            print(f"{Colors.YELLOW}Raw response from AI:{Colors.RESET}")
            print(response_content)
            print(f"{Colors.MAGENTA}{'-' * 50}{Colors.RESET}")

            # Remove markdown code blocks if present
            if response_content.startswith("```"):
                # Find the content between ``` markers
                lines = response_content.split('\n')
                # Remove first line (```json or ```)
                lines = lines[1:]
                # Remove last line if it's ```
                if lines[-1].strip() == "```":
                    lines = lines[:-1]
                response_content = '\n'.join(lines).strip()

            recommended_jobs = json.loads(response_content)
            results["recommended_jobs"] = recommended_jobs

            print(f"{Colors.CYAN}Recommended jobs:{Colors.RESET}")
            print(json.dumps(recommended_jobs, indent=2))
        except Exception as e:
            error_msg = f"Error getting recommendations: {str(e)}"
            print(f"{Colors.RED}{error_msg}{Colors.RESET}")
            results["errors"].append(error_msg)
    
    return results


# Default resume for testing (dummy data for demonstration purposes)
resume_paste = """"
Jane Smith
Senior Data Scientist & AI Engineer
Email: jane.smith@example.com | Phone: +44 7700 900000
London, United Kingdom | LinkedIn: linkedin.com/in/janesmith

PROFESSIONAL SUMMARY

Accomplished Data Scientist with 8+ years of experience in machine learning, artificial intelligence, and data analytics. 
Proven track record of developing innovative AI solutions, building predictive models, and leading data-driven initiatives. 
Expertise in Python, SQL, and cloud technologies with a strong focus on delivering business value through advanced analytics.

TECHNICAL SKILLS

Programming & Tools:
• Python (NumPy, Pandas, Scikit-learn, TensorFlow, PyTorch)
• SQL, R, JavaScript
• Git, Docker, CI/CD
• Data Visualisation (Tableau, Power BI, Matplotlib, Seaborn)

Machine Learning & AI:
• Machine Learning (Supervised & Unsupervised Learning)
• Deep Learning (Neural Networks, CNNs, RNNs, Transformers)
• Natural Language Processing (NLP)
• Computer Vision
• Large Language Models (LLMs)
• Model Deployment & MLOps

Cloud & Big Data:
• AWS (SageMaker, EC2, S3, Lambda)
• Azure (ML Studio, Data Factory)
• Google Cloud Platform (BigQuery, Vertex AI)
• Spark, Hadoop
• Data Warehousing

PROFESSIONAL EXPERIENCE

Senior Data Scientist
TechCorp Solutions, London, UK
January 2021 – Present

• Led development of recommendation system serving 2M+ users, improving engagement by 35%
• Built and deployed ML models for fraud detection, reducing false positives by 40%
• Architected end-to-end ML pipeline on AWS, reducing model deployment time from weeks to days
• Mentored team of 5 junior data scientists and conducted regular knowledge-sharing sessions
• Collaborated with product and engineering teams to integrate AI solutions into core products
• Implemented A/B testing framework to measure impact of ML models on business metrics

Data Scientist
DataInsights Ltd, Manchester, UK
March 2018 – December 2020

• Developed predictive models for customer churn, achieving 85% accuracy and saving £500K annually
• Created automated reporting dashboards using Python and Power BI for C-level executives
• Performed advanced statistical analysis on large datasets (10M+ records) to identify business opportunities
• Implemented data quality framework, improving data accuracy by 30%
• Led migration of analytics infrastructure to cloud (AWS), reducing costs by 25%

Junior Data Analyst
Analytics Pro, Birmingham, UK
June 2016 – February 2018

• Conducted exploratory data analysis and created visualisations to support business decisions
• Built SQL queries and ETL pipelines to extract insights from multiple data sources
• Developed automated reports reducing manual reporting time by 60%
• Collaborated with stakeholders to understand requirements and deliver actionable insights

EDUCATION

MSc in Artificial Intelligence
University of Edinburgh, Edinburgh, UK
2015 – 2016
Distinction | Thesis: Deep Learning Applications in Healthcare

BSc in Computer Science
University of Manchester, Manchester, UK
2012 – 2015
First Class Honours

CERTIFICATIONS

• AWS Certified Machine Learning – Specialty (2023)
• Google Cloud Professional Data Engineer (2022)
• TensorFlow Developer Certificate (2021)
• Microsoft Certified: Azure AI Engineer Associate (2021)

PROJECTS & ACHIEVEMENTS

• Published 3 research papers on NLP and computer vision in peer-reviewed conferences
• Won Best Innovation Award at company hackathon for developing AI chatbot prototype
• Open-source contributor to scikit-learn and pandas libraries
• Speaker at Data Science London meetups and PyData conferences

PROFESSIONAL MEMBERSHIPS

• Member, British Computer Society (BCS)
• Member, Institute of Analytics (IoA)
• Member, Association for Computing Machinery (ACM)

"""


# Main execution block for running standalone
if __name__ == "__main__":
    # Run with default values
    results = find_jobs(
        resume=resume_paste,
        jobs_page_url="https://www.google.com/about/careers/applications/jobs/results",
        num_jobs=5,
        num_recommendations=3
    )