"""
Send Email - Quick script to send emails via Gmail API
"""

import os
import sys
import base64
from pathlib import Path
from email.message import EmailMessage

try:
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
except ImportError:
    print("Installing required packages...")
    os.system('pip install google-auth google-auth-oauthlib google-api-python-client')
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError


def send_email(to: str, subject: str, body: str):
    """Send an email via Gmail API."""
    
    vault_path = Path(__file__).parent.parent
    credentials_dir = vault_path / 'credentials'
    creds_path = credentials_dir / 'gmail_credentials.json'
    token_path = credentials_dir / 'gmail_token.json'
    
    SCOPES = [
        'https://www.googleapis.com/auth/gmail.send',
        'https://www.googleapis.com/auth/gmail.compose',
    ]
    
    # Check credentials
    if not creds_path.exists():
        print(f"ERROR: Gmail credentials not found at: {creds_path}")
        return False
    
    # Authenticate
    creds = None
    if token_path.exists():
        try:
            creds = Credentials.from_authorized_user_file(token_path, SCOPES)
        except Exception as e:
            print(f"Could not load token: {e}")
            creds = None
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except Exception as e:
                print(f"Token refresh failed: {e}")
                creds = None
        
        if not creds:
            print("Starting OAuth flow...")
            flow = InstalledAppFlow.from_client_secrets_file(creds_path, SCOPES)
            creds = flow.run_local_server(port=0, open_browser=False)
            token_path.write_text(creds.to_json())
            print("[SUCCESS] Authentication complete!")
    
    # Build service
    service = build('gmail', 'v1', credentials=creds)
    
    # Create message
    message = EmailMessage()
    message['To'] = to
    message['From'] = 'me'
    message['Subject'] = subject
    message.set_content(body)
    
    # Encode message
    encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
    
    try:
        # Send email
        sent_message = service.users().messages().send(
            userId='me',
            body={'raw': encoded_message}
        ).execute()
        
        print("[SUCCESS] Email sent successfully!")
        print(f"Message ID: {sent_message['id']}")
        return True
        
    except HttpError as error:
        print(f"[ERROR] An error occurred: {error}")
        return False


if __name__ == '__main__':
    # Send email to mygamingchanal786@gmail.com
    to_email = "mygamingchanal786@gmail.com"
    subject = "Hello from AI Employee!"
    body = """Hi there!

This is a test email from the AI Employee system. 

Just checking in to say hello and confirm that the email automation is working correctly.

Best regards,
AI Employee Bot

---
*Sent via AI Employee Gmail Integration*
"""
    
    print(f"Sending email to: {to_email}")
    print(f"Subject: {subject}")
    print()
    
    success = send_email(to_email, subject, body)
    sys.exit(0 if success else 1)
