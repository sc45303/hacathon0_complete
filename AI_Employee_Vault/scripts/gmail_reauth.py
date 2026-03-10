"""
Gmail Re-authentication Script
Login with correct Gmail account
"""

import os
from pathlib import Path
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
import json
import shutil

# Gmail API scopes
SCOPES = [
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/gmail.compose',
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.modify'
]


def reauthenticate():
    """Re-authenticate Gmail with new account."""
    
    print("=" * 70)
    print("GMAIL RE-AUTHENTICATION")
    print("=" * 70)
    print()
    print("This will authenticate Gmail for a DIFFERENT account.")
    print()
    print("IMPORTANT:")
    print("1. Login with: mygamingchanal786@gmail.com")
    print("2. Grant all permissions")
    print("3. Old token will be replaced")
    print()
    print("=" * 70)
    print()
    
    # Paths
    vault_path = Path(__file__).parent.parent
    old_token = vault_path / "credentials" / "gmail_token.json"
    creds_file = vault_path / "credentials" / "credentials.json"
    
    # Check for credentials file
    if not creds_file.exists():
        print("ERROR: credentials.json not found!")
        print()
        print("Please create it first:")
        print("1. Go to: https://console.cloud.google.com/")
        print("2. Create a project")
        print("3. Enable Gmail API")
        print("4. Create OAuth 2.0 credentials")
        print("5. Download credentials.json")
        print("6. Save to: credentials/credentials.json")
        return
    
    # Backup old token
    if old_token.exists():
        backup = vault_path / "credentials" / "gmail_token.backup.json"
        shutil.copy(str(old_token), str(backup))
        print(f"✓ Backed up old token to: {backup}")
    
    # Start OAuth flow
    print("\nOpening browser for authentication...")
    print("Please login with: mygamingchanal786@gmail.com")
    print()
    
    flow = InstalledAppFlow.from_client_secrets_file(
        str(creds_file), SCOPES)
    
    creds = flow.run_local_server(port=8080, open_browser=True)
    
    # Extract account info
    account_email = "Unknown"
    if creds._id_token:
        account_email = creds._id_token.get('email', 'Unknown')
    
    # Save new token
    token_data = {
        "token": creds.token,
        "refresh_token": creds.refresh_token,
        "token_uri": creds.token_uri,
        "client_id": creds.client_id,
        "client_secret": creds.client_secret,
        "scopes": creds.scopes,
        "account": account_email,
        "expiry": creds.expiry.isoformat() if creds.expiry else ""
    }
    
    with open(old_token, 'w') as f:
        json.dump(token_data, f, indent=2)
    
    print()
    print("=" * 70)
    print("✅ SUCCESS!")
    print("=" * 70)
    print(f"Authenticated as: {account_email}")
    print(f"Token saved to: {old_token}")
    print()
    print("Gmail Watcher will now monitor this account!")
    print()
    print("Next steps:")
    print("1. Send test email to: " + account_email)
    print("2. Wait 2 minutes")
    print("3. Check: Needs_Action/email/ folder")
    print("4. Email should be detected!")
    print("=" * 70)


if __name__ == "__main__":
    try:
        reauthenticate()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure:")
        print("1. credentials.json exists in credentials/ folder")
        print("2. You have a browser available")
        print("3. Port 8080 is not in use")
