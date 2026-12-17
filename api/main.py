
import csv
import io
import json

from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel

from core.detector import scan_text
from core.protector import mask_sensitive_text, protect_csv_content


app = FastAPI(
    title="Sensitive Data Protection API",
    description="Detects and masks sensitive information.",
    version="1.0"
)

MAX_FILE_SIZE = 1024 * 1024  # 1 MB

HIGH_RISK_CATEGORIES = {
    "Aadhaar",
    "Payment Card",
    "Password",
    "API Key",
    "Access Token"
}

COLUMN_TYPES = {
    "email": "Email",
    "e-mail": "Email",
    "phone": "Phone",
    "mobile": "Phone",
    "pan": "PAN",
    "aadhaar": "Aadhaar",
    "aadhar": "Aadhaar",
    "card": "Payment Card",
    "payment_card": "Payment Card",
    "credit card": "Payment Card",
    "password": "Password",
    "passwd": "Password",
    "api_key": "API Key",
    "api key": "API Key",
    "secret_key": "API Key",
    "access_token": "Access Token",
    "access token": "Access Token",
    "token": "Access Token"
}


class ScanRequest(BaseModel):
    text: str


def get_risk_level(counts):
    if any(
        counts.get(category, 0) > 0
        for category in HIGH_RISK_CATEGORIES
    ):
        return "High"

    total = sum(counts.values())

    if total >= 2:
        return "Medium"

    return "Low"


def get_empty_counts():
    return {
        "Email": 0,
        "Phone": 0,
        "PAN": 0,
        "Aadhaar": 0,
        "Payment Card": 0,
        "Password": 0,
        "API Key": 0,
        "Access Token": 0
    }


def process_file_content(text, extension):

    if extension == ".csv":

        try:
            rows = list(csv.reader(
                io.StringIO(text),
                strict=True
            ))
        except csv.Error:
            raise HTTPException(
                status_code=400,
                detail="Invalid CSV file."
            )

        counts = get_empty_counts()

        if rows:
            headers = [
                heading.strip().lower()
                for heading in rows[0]
            ]

            for row in rows[1:]:

                for index, value in enumerate(row):

                    if not value.strip():
                        continue

                    heading = (
                        headers[index]
                        if index < len(headers)
                        else ""
                    )

                    category = COLUMN_TYPES.get(heading)

                    if category:
                        counts[category] += 1

                    else:
                        findings = scan_text(value)

                        for name, matches in findings.items():
                            counts[name] += len(matches)

        masked_content = protect_csv_content(text)

    else:

        if extension == ".json":
            try:
                json.loads(text)
            except json.JSONDecodeError:
                raise HTTPException(
                    status_code=400,
                    detail="Invalid JSON file."
                )

        findings = scan_text(text)

        counts = {
            category: len(values)
            for category, values in findings.items()
        }

        masked_content = mask_sensitive_text(text)

    return {
        "counts": counts,
        "total_findings": sum(counts.values()),
        "risk_level": get_risk_level(counts),
        "masked_content": masked_content
    }


@app.get("/")
def home():
    return {
        "message": "Sensitive Data Protection API is running."
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/v1/scan")
def scan(request: ScanRequest):

    text = request.text

    if not text.strip():
        raise HTTPException(
            status_code=422,
            detail="Text cannot be empty."
        )

    findings = scan_text(text)

    counts = {
        category: len(values)
        for category, values in findings.items()
    }

    return {
        "total_findings": sum(counts.values()),
        "counts": counts,
        "risk_level": get_risk_level(counts),
        "masked_text": mask_sensitive_text(text)
    }


@app.post("/protect")
def protect(request: ScanRequest):

    if not request.text.strip():
        raise HTTPException(
            status_code=422,
            detail="Text cannot be empty."
        )

    findings = scan_text(request.text)

    counts = {
        category: len(values)
        for category, values in findings.items()
    }

    return {
        "protected_text": mask_sensitive_text(request.text),
        "risk_level": get_risk_level(counts)
    }


async def read_uploaded_file(file: UploadFile):

    filename = file.filename or ""
    extension = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    if extension not in {".txt", ".csv", ".json"}:
        raise HTTPException(
            status_code=415,
            detail="Only TXT, CSV and JSON files are supported."
        )

    content = await file.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the 1 MB limit."
        )

    if not content:
        raise HTTPException(
            status_code=422,
            detail="File cannot be empty."
        )

    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="File must use UTF-8 encoding."
        )

    if not text.strip():
        raise HTTPException(
            status_code=422,
            detail="File cannot be empty."
        )

    return filename, extension, text


@app.post("/api/v1/scan-file")
async def scan_file(file: UploadFile = File(...)):

    filename, extension, text = await read_uploaded_file(file)

    result = process_file_content(text, extension)

    return {
        "filename": filename,
        "format": extension.lstrip("."),
        "total_findings": result["total_findings"],
        "counts": result["counts"],
        "risk_level": result["risk_level"],
        "masked_content": result["masked_content"]
    }


@app.post("/protect-file")
async def protect_file(file: UploadFile = File(...)):

    filename, extension, text = await read_uploaded_file(file)

    result = process_file_content(text, extension)

    return {
        "filename": filename,
        "protected_text": result["masked_content"],
        "risk_level": result["risk_level"]
    }
