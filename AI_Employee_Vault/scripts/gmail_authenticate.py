"""
Gmail Authentication Script - Re-authenticate with correct scopes
Run this to get a token with gmail.send permission
"""

import os
import sys
from pathlib import Path

# Install required packages
try:
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
except ImportError:
    print("Installing required packages...")
    os.system('pip install google-auth google-auth-oauthlib google-api-python-client')
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request


def authenticate():
    """Authenticate with Gmail API with full scopes including send."""
    
    # Define scopes - MUST include gmail.send for sending emails
    SCOPES = [
        'https://www.googleapis.com/auth/gmail.send',
        'https://www.googleapis.com/auth/gmail.compose',
        'https://www.googleapis.com/auth/gmail.readonly',
        'https://www.googleapis.com/auth/gmail.modify'
    ]
    
    # Paths
    vault_path = Path(__file__).parent.parent
    credentials_dir = vault_path / 'credentials'
    creds_path = credentials_dir / 'gmail_credentials.json'
    token_path = credentials_dir / 'gmail_token.json'
    
    # Check credentials exist
    if not creds_path.exists():
        print(f"ERROR: Gmail credentials not found at: {creds_path}")
        print("Please ensure gmail_credentials.json exists in credentials folder")
        return False
    
    print("=" * 60)
    print("Gmail Authentication - Full Access (Including Send)")
    print("=" * 60)
    print()
    print(f"Credentials: {creds_path}")
    print(f"Token will be saved to: {token_path}")
    print()
    print("Scopes requested:")
    for scope in SCOPES:
        print(f"  - {scope}")
    print()
    
    # Delete old token if exists (to force re-auth with new scopes)
    if token_path.exists():
        print("Found existing token. Deleting to force re-authentication with new scopes...")
        token_path.unlink()
        print("Old token deleted.")
        print()
    
    print("Starting OAuth flow...")
    print()
    print("INSTRUCTIONS:")
    print("1. A browser window will open (or you'll get a URL)")
    print("2. Sign in with your Gmail account")
    print("3. GRANT ALL PERMISSIONS (including 'Send emails')")
    print("4. If browser doesn't open, copy the URL and paste in browser")
    print("5. You may see a warning 'Google hasn't verified this app' - this is normal for personal projects")
    print("6. Click 'Continue' or 'Allow'")
    print()
    # Skip input prompt for automated execution
    # print("Press Enter to continue...")
    # input()
    
    try:
        # Create OAuth flow
        flow = InstalledAppFlow.from_client_secrets_file(
            str(creds_path),
            SCOPES
        )
        
        # Run local server flow (opens browser)
        print("Opening browser for authentication...")
        creds = flow.run_local_server(
            port=0,
            authorization_prompt_message='Open this URL in your browser: {url}',
            open_browser=True,
            prompt='consent'  # Force consent screen
        )
        
        # Save token
        token_path.write_text(creds.to_json())
        print()
        print("=" * 60)
        print("✅ SUCCESS! Authentication complete!")
        print("=" * 60)
        print()
        print(f"Token saved to: {token_path}")
        print()
        print("Your Gmail account now has FULL access including:")
        print("  ✅ Read emails")
        print("  ✅ Send emails")
        print("  ✅ Create drafts")
        print("  ✅ Modify labels")
        print()
        print("You can now send emails via the approval workflow!")
        print()
        
        # Test the token
        print("Testing token...")
        from googleapiclient.discovery import build
        service = build('gmail', 'v1', credentials=creds)
        profile = service.users().getProfile(userId='me').execute()
        print(f"Connected to: {profile['emailAddress']}")
        print()
        print("Ready to send emails! 🎉")
        
        return True
        
    except Exception as e:
        print()
        print("=" * 60)
        print("❌ ERROR: Authentication failed")
        print("=" * 60)
        print()
        print(f"Error details: {e}")
        print()
        print("Common issues:")
        print("  1. Credentials file is incorrect")
        print("  2. Browser blocked the popup")
        print("  3. You denied the permissions")
        print()
        print("Please try again or check the error details above.")
        return False


if __name__ == '__main__':
    success = authenticate()
    sys.exit(0 if success else 1)
