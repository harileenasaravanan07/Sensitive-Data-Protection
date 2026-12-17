# Sensitive Data Protection System

## 1. Project Overview

The Sensitive Data Protection System is an intelligent privacy framework designed to identify and mask sensitive information in text and structured files.

It detects personally identifiable information (PII) and confidential credentials, helping prevent accidental exposure of sensitive data.

The system supports direct text scanning and file-based processing through an interactive web interface.

## 2. Key Features

- Detects eight categories of sensitive information:
  - Aadhaar
  - PAN
  - Phone Number
  - Email Address
  - Payment Card
  - Password
  - API Key
  - Access Token
- Supports TXT, CSV and JSON files.
- Uses pattern-based detection and validation techniques.
- Applies category-specific masking techniques.
- Provides a REST API using FastAPI.
- Provides an interactive interface using Streamlit.
- Includes automated tests and evaluation metrics.
- Supports file-size validation and unsupported-format handling.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Frontend | Streamlit |
| Data Processing | CSV, JSON, Regular Expressions |
| API Testing | FastAPI TestClient |
| Testing Framework | Pytest |

## 4. Project Structure

```text
Sensitive_Data_Protection/
│
├── api/
│   └── main.py
│
├── app/
│   └── app.py
│
├── core/
│   ├── detector.py
│   ├── masker.py
│   └── protector.py
│
├── docs/
│   ├── evaluation_report.md
│   ├── technical_documentation.md
│   └── user_guide.md
│
├── parsers/
│   ├── csv_parser.py
│   ├── json_parser.py
│   └── txt_parser.py
│
├── recognizers/
│   ├── aadhaar_detector.py
│   ├── access_token_detector.py
│   ├── api_key_detector.py
│   ├── card_detector.py
│   ├── email_detector.py
│   ├── pan_detector.py
│   ├── password_detector.py
│   └── phone_detector.py
│
├── tests/
│   ├── evaluation/
│   ├── sample_files/
│   ├── test_api.py
│   ├── test_detectors.py
│   └── test_masker.py
│
├── main.py
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git (optional, for cloning the repository)

### Step 1: Clone the repository

```bash
git clone https://github.com/harileenasaravanan07/Sensitive-Data-Protection.git
cd Sensitive-Data-Protection
```

Alternatively, download and extract the project ZIP file.

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 6. Running the Application

The application requires two terminals.

### Terminal 1: Start the FastAPI backend

```bash
python -m uvicorn api.main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### Terminal 2: Start the Streamlit frontend

Activate the virtual environment in the second terminal, then execute:

```bash
python -m streamlit run app/app.py
```

Open the local URL displayed in the terminal, usually:

`http://localhost:8501`

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks backend availability |
| POST | `/api/v1/scan` | Scans text for sensitive information |
| POST | `/api/v1/scan-file` | Scans uploaded TXT, CSV or JSON files |
| POST | `/protect` | Protects submitted text |
| POST | `/protect-file` | Protects uploaded files |

Interactive API documentation is available at `/docs`.

## 8. Testing

Run the automated test suite using:

```bash
python -m pytest -v
```

The project previously passed 26 automated tests.

The evaluation dataset contains 160 synthetic test cases, including positive and negative examples.

Reported evaluation results:

- Precision: 1.00
- Recall: 1.00
- F1 Score: 1.00
- False Positive Rate: 0.00

Refer to `docs/evaluation_report.md` for evaluation details and limitations.

## 9. Documentation

Additional documentation is available in the `docs/` directory:

- `technical_documentation.md` – System architecture and implementation.
- `user_guide.md` – Instructions for using the application.
- `evaluation_report.md` – Testing and evaluation results.

## 10. Security and Limitations

- The application is intended for local execution.
- Use synthetic data for demonstrations and testing.
- Do not submit real Aadhaar numbers, payment card details, passwords or credentials as test data.
- Detection relies on implemented patterns, validation and contextual rules; it cannot guarantee identification of every sensitive value.
- Do not expose the local API or application publicly without an appropriate security review.

## 11. Repository

GitHub: https://github.com/harileenasaravanan07/Sensitive-Data-Protection

---

**Project:** Sensitive Data Protection System  
**Category:** Privacy and Data Security  
**Implementation:** Python, FastAPI and Streamlit