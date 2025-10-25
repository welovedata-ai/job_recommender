#!/bin/bash
# Simple cURL test for Job Recommender API

echo "========================================================================"
echo "Testing Job Recommender API with cURL"
echo "========================================================================"
echo ""

# Sample resume data
RESUME="John Smith\nSenior Data Scientist\n\nTechnical Skills:\n- Python, SQL\n- Machine Learning\n- Data Visualisation\n\nExperience: 8 years in data science and AI"

echo "📤 Sending POST request to http://localhost:8000/search-jobs"
echo ""

curl -X POST "http://localhost:8000/search-jobs" \
  -H "Content-Type: application/json" \
  -d "{
    \"resume\": \"${RESUME}\",
    \"num_jobs\": 5,
    \"num_recommendations\": 3
  }" \
  --silent \
  --show-error \
  --write-out "\n\n📊 Response Status: %{http_code}\n" | python -m json.tool

echo ""
echo "========================================================================"
echo "Test Complete"
echo "========================================================================"


