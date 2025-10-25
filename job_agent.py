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


# Default resume for testing
resume_paste = """"
Victoria Emerson PGCE, BA (Hons), RITTech, MCIPD, Dip. RSA, Sac. Dip, MInstILM, FCMI
19 Willow Green, Coalville, Leicestershire LE67 4SZ
Mob: 07904 762 103 | victoriaemersonuk@outlook.com 
LinkedIn Profile | We Love Data and AI (LMS)

Profile


Dynamic Chief Operating Officer with 20 years of experience in learning and development, technology, and quality assurance, specialising in digital commercial education and government-funded programmes. Renowned for surpassing Ofsted and other accreditation standards, I bring a wealth of knowledge in developing and delivering both in-person and online training courses. My significant achievements in e-learning and automation underscore my commitment to innovation. As a seasoned Lead IQA and End-Point Assessor, I uphold rigorous quality assurance standards, driving innovative solutions in technology development, including AI, Machine Learning, Data Analytics, and Data Science. My exceptional ability to conduct internal quality reviews, lead standardisation, and develop quality improvement plans sets me apart. As an experienced Data Analyst, I excel at transforming data into compelling stories and delivering real-time digital solutions that resonate with diverse stakeholders. My expertise lies in distilling complex data into understandable and engaging formats, bridging the gap between technical data analysis and accessible communication.

Technical Skills 


•	Statistics
•	Python, SQL
•	Data Cleaning
•	Data Mining
•	Data Visualisation
•	Cloud Computing
•	Automation	•	Advanced Proficiency in Microsoft Office 365 and Copilot
•	Machine Learning
•	Power BI 
•	Creating Dashboard and/or Reports
•	LLM Developer	•	Critical and Analytical Thinking Skills
•	Excellent Written and Verbal Communication Skills
•	Critical Thinking Skills
•	Leadership and AI
•	Ofsted Nominee
Academic and Extracurricular Activities 


•	MSc Artificial Intelligence, University of Hull (working towards PT)
•	Undertaking End Point Assessment (RQF), SL Training Limited, 2024
•	Data Analyst Level 4, Distinction, Projecting Success, 2023
•	Diploma in Leadership and AI, Institute of Leadership and AI 2023
•	ILM Level 5 Diploma in Strategic Leadership and Management, Impellus 2024
•	Cert Ed (Post Graduate Certificate in Education), Nottingham Trent University, Sep’ 2013
•	Professional Post Graduate Certificate in Educational Studies, Nottingham Trent University, Sep’ 2010
•	Bachelor’s Degree (with Honours) in Education, Nottingham Trent University, Sept’ 2009
•	Safeguarding and Safer Recruitment, ETF, 2023
•	Advancing Equality in Further Education and Employment, ETF, 2023
•	Consent for Staff (TSN), The Skills Network, 2023
•	Benefits Management in Projects, Programmes and Portfolios, bsi., 2023
•	Prevent Certifications (Awareness and Referrals), Home Office, 2023
•	Designated Safeguarding Lead (DSL) Level 3, 2023
•	Certificate in Understanding Mental Health Care Level 3, Online Learning College, 2019 
•	Nutrition and Wellbeing Level 4, Future Fit, 2022
•	AIQ Level 3 Certificate in Personal Training, ICON Training, 2019
•	AELP End Point Assessor Certificate (EPA), Innovate Awards, 2018
•	Health and Safety for Supervisors & Instructor Level 3, ITG Training, 2015
•	Safeguarding for Children and Vulnerable Adults Instructor Award, ITG Training, 2015
•	Level 4 Certificate in Lead Internal Quality Assurer (TAQA), HABC, 2015
•	Edexcel Level 4 BTEC Pro Award Teaching Employability Skills, Deloitte, 2008
•	A1 Assessor Award, New College Nottingham, 2007
•	7407 Introduction to Teaching Award, New College Nottingham, 2007
•	Level 4 Diploma in Business & Administration, Stephenson College, 2002
•	Level 3 Certificate in ICT, Stephenson College, 2001
•	GCSEs: Eight achieved, including English, grades A-C, Hind Leys Community College, 1998


			
Work Experience
			

April 2024-Present 
Academy 4PM, Pearson, Accelerate People, SIAS
Freelance Learning and Development Consultant 

•	End Point Assessment specialist (Examiner) in Data Analytics, Data Technician, Data Engineering, Machine Learning, Digital Product Manager, DevOps, and Software Developer.
•	External Quality Assurer and Subject Matter Expert for AI qualifications at SIAS.
•	Global AI Academy Tutor for Pfizer.
•	QA and AI Tutor at AI Certs™.
•	Artificial Intelligence (AI) Student Ambassador – University of Hull.
•	Further and Higher Education Consultant.
•	Curriculum Specialist and Coach.
•	Digital and Applied AI Consultant.
•	Founder of We Love Data and AI – e-Learning specialist.

June 2020 – April 2024	
Projecting Success
Chief Operating Officer (COO)

Further and Higher Education
•	Successfully managed Digital Apprenticeship provision as the Ofsted Nominee, leading to a Grade 2 (Good) in 2023. This role involved overseeing the complete inspection process, including curriculum, quality assurance, compliance, leadership, and direct engagement with Ofsted standards and procedures.
•	Managed a diverse portfolio of commercial and funded training programs for 4 years, valued at £3.6M, ensuring high-quality delivery and financial efficiency.
•	Oversaw the Self-Assessment Report (SAR)/Quality Improvement Plan (QIP) and strategically enhanced our Governance Board by recruiting an acting Ofsted Inspector.
•	Established Teacher and Lead Quality Assurer in Data Analytics, Data Science, and Applied AI on Level 3 to Level 7 Apprenticeship Programmes with Grade 1 OTLAs.
•	Safeguarding and Prevent Specialist.
•	Developed and designed e-learning in Data Analytics, Data Science and Applied AI, achieving APMG approval in 2023.
•	Change Manager – Initiated positive change to enhance outcomes for the Provider and Apprentices.

Data Analytics, Data Science, and AI:
•	Performed key data analytics and statistical analytics on organisational data to make data-driven decisions.
•	Developed machine learning models such as linear regression and time series forecasting to identify key patterns and trends in data, to predict future outcomes.
•	Deployed AI into business systems such as dynamic AI Agents to support operations.
•	Outsourced to external stakeholders to perform data literacy assessments to recommend and deploy data-driven solutions.
•	Supported in the organisation’s data architecture and improved pipelines for more efficient data flows in Microsoft Azure.
•	Developed software for internal and external stakeholders.
•	Streamlined operational processes through the implementation of advanced automation techniques, significantly enhancing efficiency and productivity within the team.

Curriculum Development
•	Designed and implemented apprenticeship curricula in Data Technician Level 3, Data Analyst Level 4, and Artificial Intelligence Level 7, significantly improving success rates from 49% to 93%, highlighting curriculum excellence and alignment with industry standards.
•	Created and received highly positive feedback for commercial courses, reflecting a strong understanding of learner and client needs.
•	Developed and gained approval for training programs by APMG for international delivery.

Equality, Diversity, and Inclusion (EDI) Initiatives:
•	Embedded EDI principles in recruitment and HR practices, contributing to a more inclusive and diverse workplace environment.



Partnerships and Events:
•	Spearheaded numerous client-facing events, including Data and AI Hackathons, with ~300 guests and key stakeholders. Successfully delivered numerous lunch and learn initiatives (AI Adventures) to internal and external stakeholders.

2018-2021
Innovate Awards & Active IQ (Freelance)
EQA and End Point Assessor

•	Freelance EQA and End Point Assessor in numerous standards including: Team Leader/Supervisor, Operations/Departmental Manager, Customer Service Practitioner and Specialist, Business Administrator, Leisure Team Member, Leisure Duty Manager, Community Activator Coach and Personal Trainer.

2018-2020 	
ICON Training, Remote Working
Curriculum and Quality Manager
•	Integral member of the Senior Leadership Team, providing strategic advice on EFSA and Ofsted regulations.
•	Led talent acquisition for the curriculum team, enhancing workforce diversity and specialisation.
•	Implemented innovative e-learning solutions addressing global training needs.
2015 - 2018	
Middleton Murray, London
Internal Quality Assurance Manager
•	Oversaw quality assurance across various business areas, including recruitment and digital marketing.
•	Championed teacher training programs and EDI initiatives, driving organisational compliance and inclusivity.
2009 - 2015	
RME Consultancy Limited, Leicester
Curriculum and Quality Manager
•	Led curriculum design and quality assurance, aligning training with business goals.
•	Coordinated Matrix Assessment accreditation and managed a national training team.
•	Achieved £1.8M in funding through successful bids, demonstrating financial acumen.
2005 – 2009
New College Nottingham, Nottingham
Teacher/Coach in Business, IT, English and Maths

1998 – 2005 Godkin & Co Chartered Accountants - Trainee Account Manager

Memberships


•	Chartered Institute for IT for IT Technicians - Member
•	Chartered Institute of Personnel Development (CIPD) – Member
•	Chartered Management Institute (CMI) – Fellow
•	Institute of Leadership and Management (ILM) - Member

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