
import io

from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_text_scan():
    response = client.post(
        "/api/v1/scan",
        json={"text": "Email: demo@example.com"}
    )

    assert response.status_code == 200
    assert response.json()["counts"]["Email"] == 1
    assert "masked_text" in response.json()


def test_empty_text_scan():
    response = client.post(
        "/api/v1/scan",
        json={"text": ""}
    )

    assert response.status_code == 422


def test_valid_txt_upload():
    response = client.post(
        "/api/v1/scan-file",
        files={
            "file": (
                "test.txt",
                b"Email: demo@example.com",
                "text/plain"
            )
        }
    )

    assert response.status_code == 200
    assert response.json()["counts"]["Email"] == 1


def test_valid_json_upload():
    content = b'{"email": "demo@example.com"}'

    response = client.post(
        "/api/v1/scan-file",
        files={
            "file": (
                "test.json",
                content,
                "application/json"
            )
        }
    )

    assert response.status_code == 200
    assert response.json()["counts"]["Email"] == 1


def test_empty_file_upload():
    response = client.post(
        "/api/v1/scan-file",
        files={
            "file": ("empty.txt", b"", "text/plain")
        }
    )

    assert response.status_code == 422


def test_unsupported_file_upload():
    response = client.post(
        "/api/v1/scan-file",
        files={
            "file": ("test.pdf", b"sample", "application/pdf")
        }
    )

    assert response.status_code == 415


def test_invalid_json_upload():
    response = client.post(
        "/api/v1/scan-file",
        files={
            "file": (
                "invalid.json",
                b'{"email": }',
                "application/json"
            )
        }
    )

    assert response.status_code == 400


def test_oversized_file_upload():
    large_content = b"A" * (1024 * 1024 + 1)

    response = client.post(
        "/api/v1/scan-file",
        files={
            "file": (
                "large.txt",
                large_content,
                "text/plain"
            )
        }
    )

    assert response.status_code == 413
