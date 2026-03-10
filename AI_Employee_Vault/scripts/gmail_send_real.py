"""
Gmail Send Real - Send emails via real Gmail API
Uses OAuth2 authentication with Gmail API
"""

import base64
from pathlib import Path
from email.mime.text import MIMEText
from typing import Optional

try:
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    GOOGLE_LIBS_AVAILABLE = True
except ImportError:
    GOOGLE_LIBS_AVAILABLE = False


def send_email_via_gmail_api(to: str, subject: str, body: str, 
                              creds_path: str, 
                              from_email: Optional[str] = None) -> str:
    """
    Send email via real Gmail API.
    
    Args:
        to: Recipient email address
        subject: Email subject
        body: Email body
        creds_path: Path to Gmail OAuth credentials (gmail_token.json)
        from_email: Sender email (optional, uses authenticated account)
    
    Returns:
        Message ID if successful
    
    Raises:
        Exception: If sending fails
    """
    
    if not GOOGLE_LIBS_AVAILABLE:
        raise ImportError(
            "Google API libraries not installed. "
            "Install with: pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib"
        )
    
    # Load credentials
    creds_path = Path(creds_path)
    if not creds_path.exists():
        raise FileNotFoundError(f"Credentials not found: {creds_path}")
    
    # Load OAuth2 credentials
    creds = Credentials.from_authorized_user_file(creds_path)
    
    # Build Gmail service
    service = build('gmail', 'v1', credentials=creds)
    
    # Create message
    message = create_message(from_email or 'me', to, subject, body)
    
    # Send message
    try:
        sent_message = service.users().messages().send(
            userId='me', 
            body=message
        ).execute()
        
        print(f'[GMAIL] Email sent to {to}')
        print(f'[GMAIL] Subject: {subject}')
        print(f'[GMAIL] Message ID: {sent_message["id"]}')
        
        return sent_message['id']
        
    except HttpError as error:
        print(f'[GMAIL ERROR] An error occurred: {error}')
        raise Exception(f'Gmail API error: {error}')


def create_message(sender: str, to: str, subject: str, message_text: str) -> dict:
    """Create a message for an email.
    
    Args:
        sender: Email address of sender
        to: Email address of recipient
        subject: Subject of email
        message_text: Text of email message
    
    Returns:
        Message dict with base64 encoded data
    """
    message = MIMEText(message_text)
    message['to'] = to
    message['from'] = sender
    message['subject'] = subject
    
    # Encode message
    encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
    
    return {
        'raw': encoded_message
    }


if __name__ == "__main__":
    # Test sending email
    import sys
    
    if len(sys.argv) < 4:
        print("Usage: python gmail_send_real.py <to> <subject> <body>")
        print("Example: python gmail_send_real.py test@example.com \"Test\" \"Hello World\"")
        sys.exit(1)
    
    to = sys.argv[1]
    subject = sys.argv[2]
    body = sys.argv[3]
    
    # Default creds path
    vault_path = Path(__file__).parent.parent
    creds_path = vault_path / "credentials" / "gmail_token.json"
    
    try:
        message_id = send_email_via_gmail_api(
            to=to,
            subject=subject,
            body=body,
            creds_path=str(creds_path)
        )
        print(f"\n✅ Email sent successfully!")
        print(f"Message ID: {message_id}")
    except Exception as e:
        print(f"\n❌ Failed to send email: {e}")
        sys.exit(1)
