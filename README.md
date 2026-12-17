# Sensitive Data Protection System

## 1. Project Overview
The Sensitive Data Protection System is a Python-based application designed to identify sensitive information in text and uploaded files and automatically mask it to prevent accidental exposure of confidential data.

The system detects eight categories of sensitive information and provides a protected output while maintaining the readability of the original content.

## 2. Key Features
- Detects eight types of sensitive information:
  - Email addresses
  - Phone numbers
  - PAN numbers
  - Aadhaar numbers
  - Payment card numbers
  - Passwords
  - API keys
  - Access tokens
- Automatically masks detected sensitive information.
- Supports TXT, CSV and JSON file uploads.
- Provides risk-level assessment.
- Displays detection counts and detailed findings.
- Provides downloadable protected output.
- Includes automated tests for masking functions.

## 3. Technologies Used
- **Programming Language:** Python
- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Data Validation:** Pydantic
- **Testing:** Pytest
- **Development Environment:** Visual Studio Code

## 4. Project Structure
- `app/` – Streamlit user interface
- `api/` – FastAPI application and endpoints
- `core/` – Detection, masking and protection logic
- `recognizers/` – Sensitive information detection modules
- `parsers/` – TXT, CSV and JSON file processing
- `tests/` – Automated test cases

## 5. How to Run the Project

### Start the FastAPI Backend
```bash
python -m uvicorn api.main:app --reload
```

### Start the Streamlit Frontend
Open a separate terminal and run:
```bash
python -m streamlit run app/app.py
```

### Access the Application
- Streamlit Interface: http://localhost:8501
- API Documentation: http://127.0.0.1:8000/docs

## 6. API Endpoints
- `GET /health` – Checks whether the API is running.
- `POST /api/v1/scan` – Scans text for sensitive information.
- `POST /api/v1/scan-file` – Scans uploaded TXT, CSV and JSON files.

## 7. Testing
Automated tests were executed using Pytest.

**Latest test result:** 8 passed.

The tests cover masking functions for all eight supported sensitive information categories.

## 8. Expected Output
The application displays:
- Total sensitive items detected
- Category-wise detection counts
- Detailed detection findings
- Risk assessment
- Masked and protected output
- Download option for protected content

## 9. Conclusion
The Sensitive Data Protection System demonstrates how automated detection and masking techniques can help protect confidential information. It combines a modular Python-based detection engine, REST API and interactive interface to provide a basic sensitive data protection solution.