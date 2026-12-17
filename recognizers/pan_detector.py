
import re

def detect_pan(text):

    pan_pattern = r'\b[A-Z]{5}[0-9]{4}[A-Z]\b'

    pans = re.findall(pan_pattern, text)

    return pans
