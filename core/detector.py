
from recognizers.email_detector import detect_email
from recognizers.phone_detector import detect_phone
from recognizers.pan_detector import detect_pan
from recognizers.aadhaar_detector import detect_aadhaar
from recognizers.card_detector import detect_card
from recognizers.password_detector import detect_password
from recognizers.api_key_detector import detect_api_keys
from recognizers.access_token_detector import detect_access_tokens


def scan_text(text):

    return {
        "Email": detect_email(text),
        "Phone": detect_phone(text),
        "PAN": detect_pan(text),
        "Aadhaar": detect_aadhaar(text),
        "Payment Card": detect_card(text),
        "Password": detect_password(text),
        "API Key": detect_api_keys(text),
        "Access Token": detect_access_tokens(text)
    }

HIGH_RISK_TYPES = {
    "Aadhaar",
    "Payment Card",
    "Password",
    "API Key",
    "Access Token"
}


def scan_findings(text):
    detected_data = scan_text(text)
    findings = []
    search_positions = {}

    for category, values in detected_data.items():

        for value in values:
            start_search = search_positions.get(
                (category, value), 0
            )

            start = text.find(value, start_search)

            if start == -1:
                start = text.find(value)

            if start == -1:
                continue

            end = start + len(value)

            search_positions[(category, value)] = end

            # Basic heuristic confidence score
            confidence = 0.90

            if category in {
                "Password",
                "API Key",
                "Access Token"
            }:
                confidence = 0.95

            risk = (
                "High"
                if category in HIGH_RISK_TYPES
                else "Medium"
            )

            findings.append({
                "type": category,
                "start": start,
                "end": end,
                "confidence": confidence,
                "risk": risk
            })

    return findings
def scan_findings(text):
    results = scan_text(text)
    findings = []

    high_risk = [
        "Password",
        "API Key",
        "Payment Card",
        "Access Token",
        "Aadhaar"
    ]

    for data_type, values in results.items():
        for value in values:
            start = text.find(value)

            if start == -1:
                continue

            findings.append({
                "type": data_type,
                "start": start,
                "end": start + len(value),
                "confidence": 0.95,
                "risk": (
                    "High"
                    if data_type in high_risk
                    else "Medium"
                )
            })

    return findings

def scan_findings(text):
    detected_data = scan_text(text)
    findings = []
    search_positions = {}

    high_risk = [
        "Password",
        "API Key",
        "Access Token",
        "Payment Card",
        "Aadhaar"
    ]

    for category, values in detected_data.items():
        for value in values:
            key = (category, value)
            start_search = search_positions.get(key, 0)

            start = text.find(value, start_search)

            if start == -1:
                start = text.find(value)

            if start == -1:
                continue

            end = start + len(value)

            findings.append({
                "type": category,
                "start": start,
                "end": end,
                "confidence": 0.95,
                "risk": "High" if category in high_risk else "Medium"
            })

            search_positions[key] = end

    return findings
