
import re

def detect_phone(text):

    phone_pattern = r'\b[6-9]\d{9}\b'

    phones = re.findall(phone_pattern, text)

    return phones
