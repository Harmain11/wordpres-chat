from instagrapi import Client

client = Client()

username = "dryfasting_project"
REDACTED_SECRET_ASSIGNMENT =REDACTED_SECRET

# This will prompt for the verification code
try:
    client.login(username, password)
except Exception as e:
    if "Two-factor authentication required" in str(e):
        verification_code = input("Enter 2FA code: ")  # Ask user to enter the code
        client.login(username, password, verification_code=REDACTED_SECRET
    else:
        print("Login failed:", e)
