
# Sensitive Data Protection System
## Technical Documentation

### 1. Project Overview

The Sensitive Data Protection System is a Python-based application designed to detect, identify and mask sensitive information from text and uploaded files.

The system helps prevent accidental exposure of confidential information by replacing detected sensitive values with masked representations.

### 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend REST API |
| Streamlit | User interface |
| Regular Expressions | Pattern-based detection |
| Pydantic | Request validation |
| Pytest | Automated testing |
| JSON, CSV, TXT | Supported file formats |

### 3. System Architecture

The application follows a modular architecture consisting of:

1. User Interface Layer
2. API Layer
3. Detection Layer
4. Masking Layer
5. File Processing Layer
6. Testing Layer

#### Data Flow

User Input / File Upload
        ↓
Streamlit Interface
        ↓
FastAPI Backend
        ↓
File Parser / Text Processing
        ↓
Sensitive Data Detection
        ↓
Masking Engine
        ↓
Protected Output
        ↓
Display / Download

### 4. Sensitive Data Categories

The system supports eight categories:

| Category | Description |
|---|---|
| Aadhaar | Aadhaar identification numbers |
| PAN | Permanent Account Number |
| Phone | Mobile phone numbers |
| Email | Email addresses |
| Payment Card | Credit and debit card numbers |
| Password | Password values |
| API Key | API keys and secret keys |
| Access Token | Authentication access tokens |

### 5. Project Modules

#### 5.1 User Interface – app/app.py

- Developed using Streamlit.
- Accepts text input and file uploads.
- Displays detection counts and risk levels.
- Displays masked output.
- Allows users to download protected content.

#### 5.2 API Layer – api/main.py

- Developed using FastAPI.
- Receives text and file inputs.
- Validates uploaded files.
- Processes detection requests.
- Returns detection results and masked content.

#### 5.3 Detection Layer – core/detector.py

- Coordinates the eight sensitive-data recognizers.
- Processes input text.
- Returns detected values grouped by category.

#### 5.4 Recognizer Modules – recognizers/

Individual recognizers identify specific sensitive information using regular expressions and validation techniques.

The payment card detector uses Luhn validation, while the Aadhaar detector uses Verhoeff checksum validation.

#### 5.5 Masking Layer – core/masker.py

- Applies category-specific masking functions.
- Protects sensitive values.
- Preserves selected trailing characters where applicable.
- Fully masks passwords.

#### 5.6 Protection Layer – core/protector.py

- Coordinates detection and masking.
- Processes CSV content.
- Uses sensitive column headings to identify values.
- Produces protected text and file content.

#### 5.7 Parser Modules – parsers/

The parser modules support:
- TXT file processing
- CSV file processing
- JSON file processing

### 6. Supported API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Check API status |
| POST | /api/v1/scan | Scan text |
| POST | /api/v1/scan-file | Scan uploaded files |
| POST | /protect | Protect text |
| POST | /protect-file | Protect uploaded files |

### 7. File Validation

The application supports TXT, CSV and JSON files.

Validation includes:
- File extension checking.
- UTF-8 text decoding.
- Empty file validation.
- Maximum file size of 1 MB.
- JSON and CSV format validation where applicable.

### 8. Risk Classification

The system classifies findings into risk levels.

High Risk:
- Aadhaar
- Payment Card
- Password
- API Key
- Access Token

Medium Risk:
- PAN
- Phone
- Email

### 9. Testing

The project uses Pytest for automated testing.

The evaluation dataset contains 160 synthetic test cases, consisting of 80 positive and 80 negative examples.

The evaluation metrics include:
- Precision
- Recall
- F1 Score
- False Positive Rate

The detailed results are documented in evaluation_report.md.

### 10. Security Considerations

- Synthetic data should be used during testing.
- Real credentials and personal identification numbers should not be included in test datasets.
- The application is intended for local execution.
- Sensitive values should not be exposed unnecessarily in application outputs or logs.
- Masked content should be used when displaying or downloading protected information.

### 11. Conclusion

The system combines pattern-based detection, validation techniques, file processing and masking to provide a modular sensitive-data protection solution.

Its modular architecture allows individual recognizers and protection functions to be maintained and improved independently.
