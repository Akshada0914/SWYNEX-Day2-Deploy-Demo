# SWYNEX Cloud Computing Internship

## Day 02 - Deploy Demo

## 1. Project Overview

The Cloud Resource Monitoring Dashboard is a simulated
cloud web application deployed in a local sandbox
environment using Python Flask.

The application processes synthetic cloud resource data
and displays resource usage, requests, storage capacity
and unit cost information.

## 2. Objectives

- Deploy a functional web application locally.
- Process the supplied synthetic practice dataset.
- Display cloud resource information.
- Implement input validation and error handling.
- Verify deployment through validation tests.
- Ensure reproducibility and security.

## 3. Technologies Used

- Python 3.13.3
- Flask 3.1.3
- Werkzeug 3.1.9
- HTML5
- CSS3
- CSV
- Visual Studio Code
- Windows PowerShell
- Python Virtual Environment

## 4. System Architecture

Browser
|
v
Local Flask Web Server (127.0.0.1:5000)
|
v
Input Validation and Data Processing
|
v
Working CSV Dataset
|
v
HTML and CSS Dashboard / Error Page

This is a small local deployment baseline.
Its relationship to the Day 1 architecture should
be documented after comparing both designs.

## 5. Input Dataset

The supplied practice dataset contains 24 synthetic
records and five fields:

| Field       | Description              |
| ----------- | ------------------------ |
| component   | Cloud resource component |
| environment | Deployment environment   |
| requests    | Number of requests       |
| storage_gb  | Storage in GB            |
| unit_cost   | Synthetic unit cost      |

No currency is assumed for unit_cost.

## 6. Original-to-Output Workflow

1. Preserve the original practice-data.csv.
2. Create a separate working-data.csv.
3. Read the working dataset using Python.
4. Validate all required fields.
5. Calculate total records, requests and storage.
6. Render the results using Flask and HTML.
7. Display meaningful errors for invalid inputs.
8. Record validation results and screenshots.
9. Restore the valid working dataset after testing.

The original input data remains unchanged.

## 7. Application Features

- Cloud resource monitoring dashboard
- Total record count
- Total request count
- Total storage usage
- Resource details table
- Health-check endpoint
- Input validation
- Custom error page
- Responsive user interface

## 8. Installation and Setup

Create a virtual environment:

    python -m venv venv

Activate the environment on Windows:

    .\venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

Create the working dataset:

    Copy-Item "data\practice-data.csv" "output\working-data.csv"

Start the Flask application:

    python app.py

Open the dashboard:

    http://127.0.0.1:5000

Health-check endpoint:

    http://127.0.0.1:5000/health

## 9. Validation Rules

The following constraints are project assumptions:

- All five required fields must be present.
- Missing field values are not accepted.
- Component must be compute, storage or network.
- Environment must be local or preview.
- Requests must be a non-negative integer.
- Storage and unit cost must be finite,
  non-negative numbers.
- Empty or missing datasets are rejected.

## 10. Validation Testing

| Test ID | Test Case         | Expected Result |
| ------- | ----------------- | --------------- |
| T01     | Normal input      | HTTP 200        |
| T02     | Missing input     | HTTP 400        |
| T03     | Negative requests | HTTP 400        |

Observed results are documented in:

validation/validation-results.csv

The synthetic invalid test input is available in:

validation/invalid-test-input.csv

## 11. Deployment Evidence

Screenshots are available in the screenshots folder.

- 01-dashboard-deployment.png
- 02-health-check.png
- 03-flask-server.png
- 04-test-normal-input.png
- 05-test-missing-input.png
- 06-test-invalid-input.png

## 12. Security Considerations

- Application runs on localhost only.
- No real cloud accounts are accessed.
- No API keys or passwords are stored.
- All practice data is synthetic.
- Flask debug mode is disabled.
- Invalid input is rejected.

## 13. Assumptions

- The supplied dataset represents fictional resources.
- The application is intended for demonstration.
- Validation constraints are defined for this project.
- CSV is used instead of a production database.
- mock-input.json is retained as a reference input.

## 14. Limitations

- Local deployment only.
- No real-time cloud monitoring.
- No production database integration.
- No user authentication.
- No automatic scaling.
- Flask development server is not production-ready.
- Health endpoint verifies application availability,
  not dataset validity.

## 15. Future Enhancements

- Docker containerization
- Cloud deployment
- Database integration
- Authentication and authorization
- CI/CD pipeline integration
- Real-time monitoring and logging

## 16. Conclusion

The project demonstrates a local sandbox deployment
using Flask, synthetic cloud resource data, input
validation, error handling and reproducible setup.

## Developed By

Siddhi Devanand Ghadge

SWYNEX Cloud Computing Internship

Day 02 - Deploy Demo
