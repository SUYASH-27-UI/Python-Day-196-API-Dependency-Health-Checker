# Python-Day-196-API-Dependency-Health-Checker
# Python Day 196 – Automated API Dependency Health Checker

## Description
A Python monitoring tool that checks multiple API endpoints concurrently and generates a health report.

## Features
- Reads endpoints from a text file.
- Checks HTTP response status.
- Measures response time.
- Uses concurrent execution.
- Handles connection errors and timeouts.
- Exports results to CSV.

## Files
- `api_health_checker.py`
- `apis.txt`
- `api_health_report.csv` (generated)

## Run
```bash
python api_health_checker.py
```

## Technologies
- Python
- urllib
- ThreadPoolExecutor
- CSV
- time

## Learning Outcomes
Practiced HTTP monitoring, concurrent execution, exception handling, and automated reporting.
