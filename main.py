
from core.detector import scan_text

# Sample input for testing
text = """
Email: demo@example.com
Phone: 9876543210
PAN: ABCDE1234F
Aadhaar: 1234 5678 9012
Card: 4111111111111111
Password: DemoPassword123
API_KEY: demo_fake_key_123456789
"""

# Scan all sensitive information
results = scan_text(text)

print("\nSENSITIVE DATA SCAN RESULTS")
print("----------------------------")

for category, findings in results.items():
    print(category, ":", len(findings), "found")




