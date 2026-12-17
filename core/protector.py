
import csv
import os

from core.detector import scan_text
from core.masker import (
    mask_email,
    mask_phone,
    mask_pan,
    mask_aadhaar,
    mask_card,
    mask_password,
    mask_api_key,
    mask_access_token
)
from parsers.csv_parser import read_csv_file
from parsers.txt_parser import read_txt_file


# Mapping between sensitive data categories and masking functions
MASKING_FUNCTIONS = {
    "Email": mask_email,
    "Phone": mask_phone,
    "PAN": mask_pan,
    "Aadhaar": mask_aadhaar,
    "Payment Card": mask_card,
    "Password": mask_password,
    "API Key": mask_api_key,
    "Access Token": mask_access_token
}


# Identify sensitive CSV columns using their headings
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
    "password": "Password",
    "passwd": "Password",
    "api_key": "API Key",
    "api key": "API Key",
    "secret_key": "API Key",
    "access_token": "Access Token",
    "access token": "Access Token",
    "token": "Access Token"
}


# Automatically detect and mask sensitive information in text
def mask_sensitive_text(text):

    results = scan_text(text)
    masked_text = text

    for category, findings in results.items():

        mask_function = MASKING_FUNCTIONS.get(category)

        if not mask_function:
            continue

        for finding in findings:
            masked_value = mask_function(finding)
            masked_text = masked_text.replace(
                finding, masked_value
            )

    return masked_text


# Read and protect a TXT file
def protect_txt_file(file_path):

    original_text = read_txt_file(file_path)

    if not original_text:
        print("No content found in the file.")
        return

    protected_text = mask_sensitive_text(original_text)

    output_path = "protected_output.txt"

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(protected_text)

    print("\nPROTECTED FILE CONTENT:")
    print("-----------------------")
    print(protected_text)
    print("\nProtected file saved successfully!")

    return protected_text


# Protect CSV content while preserving rows and columns
def protect_csv_content(original_text):

    rows = list(csv.reader(
        original_text.splitlines(),
        strict=True
    ))

    if not rows:
        return original_text

    headers = [
        heading.strip().lower()
        for heading in rows[0]
    ]

    for row in rows[1:]:

        for index, value in enumerate(row):

            if not value.strip():
                continue

            heading = headers[index] if index < len(headers) else ""

            category = COLUMN_TYPES.get(heading)

            if category:
                mask_function = MASKING_FUNCTIONS[category]
                row[index] = mask_function(value)

            else:
                row[index] = mask_sensitive_text(value)

    from io import StringIO

    output = StringIO()
    writer = csv.writer(output)
    writer.writerows(rows)

    return output.getvalue()


# Read and protect a CSV file
def protect_csv_file(file_path):

    original_text = read_csv_file(file_path)

    if not original_text:
        print("No content found in the CSV file.")
        return

    protected_text = protect_csv_content(original_text)

    output_path = "protected_output.csv"

    with open(
        output_path,
        "w",
        encoding="utf-8",
        newline=""
    ) as file:
        file.write(protected_text)

    print("\nPROTECTED CSV CONTENT:")
    print("----------------------")
    print(protected_text)
    print("\nProtected CSV saved successfully!")

    return protected_text


# Main program
if __name__ == "__main__":

    print("SCANNING TEXT FILE...")
    protect_txt_file("Sensitive_Data_Protection/sample_input.txt")

    print("\nSCANNING CSV FILE...")
    protect_csv_file("Sensitive_Data_Protection/sample_input.csv")
