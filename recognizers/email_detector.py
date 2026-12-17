
import re

def detect_email(text):

    email_pattern = r'[\w.-]+@[\w.-]+\.\w+'

    emails = re.findall(email_pattern, text)

    return emails
