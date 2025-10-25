@echo off
REM Simple cURL test for Job Recommender API (Windows)

echo ========================================================================
echo Testing Job Recommender API with cURL
echo ========================================================================
echo.

echo Sending POST request to http://localhost:8000/search-jobs
echo.

curl -X POST "http://localhost:8000/search-jobs" ^
  -H "Content-Type: application/json" ^
  -d "{\"resume\": \"John Smith - Senior Data Scientist with 8 years experience in Python, Machine Learning, and Data Analytics\", \"num_jobs\": 5, \"num_recommendations\": 3}"

echo.
echo.
echo ========================================================================
echo Test Complete
echo ========================================================================


