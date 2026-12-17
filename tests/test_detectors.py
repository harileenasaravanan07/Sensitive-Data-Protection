
from recognizers.email_detector import detect_email
from recognizers.phone_detector import detect_phone
from recognizers.pan_detector import detect_pan
from recognizers.aadhaar_detector import (
    detect_aadhaar,
    is_valid_verhoeff
)
from recognizers.card_detector import detect_card
from recognizers.password_detector import detect_password
from recognizers.api_key_detector import detect_api_keys
from recognizers.access_token_detector import detect_access_tokens


def make_valid_aadhaar_test_number():
    prefix = "23456789012"

    return next(
        prefix + str(digit)
        for digit in range(10)
        if is_valid_verhoeff(prefix + str(digit))
    )


def test_email_detection():
    assert detect_email("Email: demo@example.com") == ["demo@example.com"]
    assert detect_email("Invalid email: demo@") == []


def test_phone_detection():
    assert detect_phone("Phone: 9876543210") == ["9876543210"]
    assert detect_phone("Phone: 1234567890") == []


def test_pan_detection():
    assert detect_pan("PAN: ABCDE1234F") == ["ABCDE1234F"]
    assert detect_pan("PAN: ABC123") == []


def test_aadhaar_detection():
    valid_number = make_valid_aadhaar_test_number()
    invalid_number = valid_number[:-1] + str(
        (int(valid_number[-1]) + 1) % 10
    )

    assert detect_aadhaar(f"Aadhaar: {valid_number}") == [valid_number]
    assert detect_aadhaar(f"Aadhaar: {invalid_number}") == []


def test_aadhaar_checksum_validation():
    valid_number = make_valid_aadhaar_test_number()

    assert is_valid_verhoeff(valid_number) is True


def test_card_detection():
    assert detect_card("Credit card: 4532015112830366") == [
        "4532015112830366"
    ]
    assert detect_card("Credit card: 4532015112830367") == []


def test_password_detection():
    assert detect_password("password: hello123") == ["hello123"]
    assert detect_password("No password here") == []


def test_api_key_detection():
    assert detect_api_keys("API Key: abcdefghijklmnop") == [
        "abcdefghijklmnop"
    ]
    assert detect_api_keys("No API key here") == []


def test_access_token_detection():
    assert detect_access_tokens("access_token: abcdefghijklmnop") == [
        "abcdefghijklmnop"
    ]
    assert detect_access_tokens("No token here") == []
