
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Sensitive Data Protection",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Sensitive Data Protection System")
st.write(
    "Detect sensitive information in text and files, "
    "assess privacy risk, and mask confidential data."
)

st.divider()

# Sensitive data categories
CATEGORIES = [
    "Email",
    "Phone",
    "PAN",
    "Aadhaar",
    "Payment Card",
    "Password",
    "API Key",
    "Access Token"
]

HIGH_RISK = [
    "Aadhaar",
    "Payment Card",
    "Password",
    "API Key",
    "Access Token"
]


def calculate_risk(counts):
    if any(counts.get(category, 0) > 0 for category in HIGH_RISK):
        return "High"

    if sum(counts.values()) > 0:
        return "Medium"

    return "Low"


def display_results(result, output_key):
    counts = result.get("counts", {})
    total = result.get("total_findings", sum(counts.values()))

    st.subheader("Detection Summary")
    st.metric("Total Sensitive Items Found", total)

    st.write("### Category-wise Findings")

    columns = st.columns(4)

    for index, category in enumerate(CATEGORIES):
        with columns[index % 4]:
            st.metric(category, counts.get(category, 0))

    risk = calculate_risk(counts)

    st.subheader("Risk Assessment")

    if risk == "High":
        st.error("Risk Level: High")
    elif risk == "Medium":
        st.warning("Risk Level: Medium")
    else:
        st.success("Risk Level: Low")

    protected_text = result.get(
        "masked_text",
        result.get("masked_content", "")
    )

    st.subheader("Protected Output")

    if protected_text:
        st.code(protected_text, language="text")

        st.download_button(
            label="Download Protected File",
            data=protected_text,
            file_name=output_key,
            mime="text/plain"
        )
    else:
        st.info("No protected output was returned.")


# Input selection
st.subheader("Choose Input Method")

input_method = st.radio(
    "Select how you want to scan your data:",
    ["Enter Text", "Upload File"],
    horizontal=True
)

if input_method == "Enter Text":

    user_text = st.text_area(
        "Enter text to scan",
        height=200,
        placeholder="Example: Contact: demo@example.com Password: demoPass123!"
    )

    if st.button("Scan and Protect Text", type="primary"):

        if not user_text.strip():
            st.warning("Please enter some text before scanning.")

        else:
            try:
                with st.spinner("Scanning your text..."):

                    response = requests.post(
                        f"{API_URL}/api/v1/scan",
                        json={"text": user_text},
                        timeout=30
                    )

                if response.status_code == 200:
                    result = response.json()
                    display_results(result, "protected_output.txt")

                else:
                    st.error(
                        f"API Error ({response.status_code}): "
                        f"{response.text}"
                    )

            except requests.exceptions.ConnectionError:
                st.error(
                    "Cannot connect to FastAPI. "
                    "Please make sure the backend is running."
                )

            except requests.exceptions.Timeout:
                st.error("The request took too long. Please try again.")

            except requests.exceptions.RequestException as error:
                st.error(f"Request failed: {error}")


else:

    uploaded_file = st.file_uploader(
        "Upload a TXT, CSV, or JSON file",
        type=["txt", "csv", "json"]
    )

    if uploaded_file is not None:

        st.write("Selected file:", uploaded_file.name)

        if st.button("Scan and Protect File", type="primary"):

            try:
                with st.spinner("Scanning your file..."):

                    files = {
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type
                        )
                    }

                    response = requests.post(
                        f"{API_URL}/api/v1/scan-file",
                        files=files,
                        timeout=30
                    )

                if response.status_code == 200:
                    result = response.json()

                    extension = uploaded_file.name.rsplit(".", 1)[-1].lower()

                    display_results(
                        result,
                        f"protected_output.{extension}"
                    )

                else:
                    st.error(
                        f"API Error ({response.status_code}): "
                        f"{response.text}"
                    )

            except requests.exceptions.ConnectionError:
                st.error(
                    "Cannot connect to FastAPI. "
                    "Please make sure the backend is running."
                )

            except requests.exceptions.Timeout:
                st.error("The request took too long. Please try again.")

            except requests.exceptions.RequestException as error:
                st.error(f"Request failed: {error}")

st.divider()

st.caption(
    "Sensitive Data Protection | Local Privacy Scanning System"
)
