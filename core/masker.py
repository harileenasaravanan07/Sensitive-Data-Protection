def mask_email(email):
    username, domain = email.split("@", 1)

    if len(username) <= 1:
        return "*" * len(username) + "@" + domain

    return username[0] + "*" * (len(username) - 1) + "@" + domain


def mask_phone(phone):
    digits = "".join(ch for ch in phone if ch.isdigit())
    return "X" * (len(digits) - 4) + digits[-4:]


def mask_pan(pan):
    return "XXXXX" + pan[5:]


def mask_aadhaar(aadhaar):
    digits = "".join(ch for ch in aadhaar if ch.isdigit())
    return "XXXX XXXX " + digits[-4:]


def mask_card(card):
    digits = "".join(ch for ch in card if ch.isdigit())
    return "X" * (len(digits) - 4) + digits[-4:]


def mask_password(password):
    return "*" * len(password)


def mask_api_key(api_key):
    if len(api_key) <= 4:
        return "*" * len(api_key)

    return "*" * (len(api_key) - 4) + api_key[-4:]
if __name__ == "__main__":

    print("MASKING TEST RESULTS")
    print("--------------------")

    print("Email:", mask_email("demo@example.com"))
    print("Phone:", mask_phone("9876543210"))
    print("PAN:", mask_pan("ABCDE1234F"))
    print("Aadhaar:", mask_aadhaar("1234 5678 9012"))
    print("Card:", mask_card("4111111111111111"))
    print("Password:", mask_password("DemoPassword123"))
    print("API Key:", mask_api_key("demo_fake_key_123456789"))


def mask_access_token(token):
    if len(token) <= 4:
        return "*" * len(token)

    return "*" * (len(token) - 4) + token[-4:]