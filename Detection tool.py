# ================================================


# --------------------------------------------------
# Function: detect_spoofed_email
# Purpose: Check if sender email looks fake
# --------------------------------------------------


def detect_spoofed_email(sender):
# Simple detection: free emails pretending to be companies
suspicious_patterns = [
r"support@.*gmail.com", # Company support using Gmail
r"noreply@.*yahoo.com", # No‑reply using Yahoo
r".*@outlook.com", # Random Outlook emails
]


for pattern in suspicious_patterns:
if re.match(pattern, sender.lower()): # Match against patterns
return True # Looks spoofed


return False # Looks normal


# -----------------------------------------------------
# MAIN FUNCTION: analyze_email
# Combines all checks and generates final report
# -----------------------------------------------------


def analyze_email(sender, subject, body):
report = {} # Dictionary to hold results


# Step 1: Check sender authenticity
report["spoofed_sender"] = detect_spoofed_email(sender)


# Step 2: Check keywords in subject + body
combined_text = subject + " " + body
report["keywords"] = detect_suspicious_keywords(combined_text)


# Step 3: Check URLs in body
all_urls, bad_urls = detect_suspicious_links(body)
report["urls_found"] = all_urls
report["suspicious_urls"] = bad_urls


# Step 4: Final phishing risk score (simple formula)
score = 0
score += len(report["keywords"]) * 10
score += len(bad_urls) * 20
if report["spoofed_sender"]:
score += 30


report["risk_score"] = min(score, 100) # Cap at 100


return report # Return full analysis result


# -----------------------------------------------------
# DEMO EXECUTION FOR TESTING
# -----------------------------------------------------


if __name__ == "__main__":


sender = "support@gmail.com" # Example spoofed email
subject = "Urgent: Verify your bank account now"
body = """
Dear user,
Your account has been suspended.
Please login using the link below:
https://secure-login-bank-verification.ru/login
""" # Example phishing email body


result = analyze_email(sender, subject, body) # Run analysis


print("\n===== EMAIL PHISHING REPORT =====")
for key, value in result.items():
print(f"{key}: {value}") # Print each result line by line
