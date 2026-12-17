
# Sensitive Data Protection System
## Installation and User Guide

### 1. Introduction

This guide explains how to install, configure and use the Sensitive Data Protection System.

The application detects and masks sensitive information from text and uploaded TXT, CSV and JSON files.

### 2. System Requirements

- Windows, Linux or macOS
- Python 3.10 or later
- Visual Studio Code (recommended)
- Internet connection for initial dependency installation

### 3. Project Setup

#### Step 1: Open the Project

Open the Sensitive_Data_Protection folder in Visual Studio Code.

#### Step 2: Create a Virtual Environment

Open the VS Code terminal and execute:

    python -m venv .venv

#### Step 3: Activate the Virtual Environment

For Windows PowerShell:

    .\.venv\Scripts\Activate.ps1

If PowerShell blocks activation, execute:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

Then activate the environment again.

#### Step 4: Install Dependencies

Run:

    python -m pip install -r requirements.txt

### 4. Running the Application

The application requires two terminal sessions.

#### Terminal 1: Start the Backend

Activate the virtual environment and execute:

    python -m uvicorn api.main:app --reload

The FastAPI backend runs at:

    http://127.0.0.1:8000

API documentation is available at:

    http://127.0.0.1:8000/docs

#### Terminal 2: Start the Frontend

Activate the virtual environment and execute:

    python -m streamlit run app/app.py

Open the local URL displayed in the terminal.

### 5. Using the Application

#### Text Scanning

1. Open the Streamlit application.
2. Select the text scanning option.
3. Enter the text to be scanned.
4. Submit the input.
5. Review the detected categories and counts.
6. View the masked output.

#### File Scanning

1. Select the file upload option.
2. Upload a TXT, CSV or JSON file.
3. Submit the file for processing.
4. Review the detection results.
5. View the masked content.
6. Download the protected output.

### 6. Supported File Formats

| Format | Supported |
|---|---|
| TXT | Yes |
| CSV | Yes |
| JSON | Yes |
| PDF | No |

Maximum supported upload size: 1 MB.

### 7. API Usage

The backend provides the following endpoints:

- GET /health – Check API availability.
- POST /api/v1/scan – Scan text.
- POST /api/v1/scan-file – Scan an uploaded file.
- POST /protect – Protect text.
- POST /protect-file – Protect an uploaded file.

Interactive API testing can be performed through the FastAPI Swagger documentation.

### 8. Running Automated Tests

To execute the project test suite:

    python -m pytest -v

To execute the evaluation dataset:

    python tests/evaluation/run_evaluation.py

### 9. Troubleshooting

**Problem: Python command not recognized**

Check whether Python is installed and added to PATH.

**Problem: Module not found**

Activate the virtual environment and reinstall dependencies.

**Problem: Port already in use**

Stop the existing application process or use another available port.

**Problem: File upload rejected**

Check that the file is TXT, CSV or JSON, is not empty and does not exceed 1 MB.

### 10. Important Security Note

Use synthetic data for demonstrations and testing. Do not upload real Aadhaar numbers, PAN details, payment card information, passwords or production credentials.

The application is intended for local use and should not be exposed publicly without additional security controls.

### 11. Conclusion

Following this guide allows users to install, execute and test the Sensitive Data Protection System locally.
