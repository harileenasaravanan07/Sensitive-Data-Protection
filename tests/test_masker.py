
from core.masker import (
    mask_email,
    mask_phone,
    mask_pan,
    mask_aadhaar,
    mask_card,
    mask_password,
    mask_api_key
)


def test_email_masking():
    assert mask_email("demo@example.com") == "d***@example.com"


def test_phone_masking():
    assert mask_phone("9876543210") == "XXXXXX3210"


def test_pan_masking():
    assert mask_pan("ABCDE1234F") == "XXXXX1234F"


def test_aadhaar_masking():
    assert mask_aadhaar("1234 5678 9012") == "XXXX XXXX 9012"


def test_card_masking():
    assert mask_card("4111111111111111") == "XXXXXXXXXXXX1111"


def test_password_masking():
    result = mask_password("DemoPassword123")
    assert "*" in result
    assert "DemoPassword123" not in result


def test_api_key_masking():
    result = mask_api_key("demo_fake_key_123456789")
    assert result.endswith("6789")
    assert "demo_fake_key_123456789" not in result

from core.masker import mask_access_token


def test_access_token_masking():
    token = "demo_access_token_123456789"
    masked = mask_access_token(token)

    assert masked.endswith("6789")
    assert masked != token
    assert len(masked) == len(token)

