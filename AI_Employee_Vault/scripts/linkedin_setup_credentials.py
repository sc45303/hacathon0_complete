"""
LinkedIn Authentication - Save your credentials
"""

import json
import sys
from pathlib import Path
from getpass import getpass


def save_linkedin_credentials():
    """Save LinkedIn credentials to vault."""

    print("=" * 60)
    print("LinkedIn Authentication Setup")
    print("=" * 60)
    print()

    # Determine vault path
    vault_path = Path(__file__).parent.parent
    credentials_dir = vault_path / "credentials"
    credentials_dir.mkdir(parents=True, exist_ok=True)

    credentials_file = credentials_dir / "linkedin_credentials.json"

    print(f"Credentials will be saved to: {credentials_file}")
    print()

    # Get credentials
    email = input("Enter your LinkedIn email: ").strip()
    password = getpass("Enter your LinkedIn password: ").strip()

    if not email or not password:
        print("ERROR: Email and password are required!")
        return False

    # Save credentials
    creds = {
        "email": email,
        "password": password,
        "created": Path().stat().st_mtime
    }

    credentials_file.write_text(json.dumps(creds, indent=2))

    print()
    print("=" * 60)
    print("SUCCESS! LinkedIn credentials saved.")
    print("=" * 60)
    print()
    print("You can now run: python post_linkedin_claude.py")
    print()

    # Security warning
    print("⚠️  SECURITY NOTE:")
    print("   - These credentials are stored in plain text")
    print("   - Keep your vault secure and backed up")
    print("   - Never commit credentials to version control")
    print()

    return True


if __name__ == '__main__':
    success = save_linkedin_credentials()
    sys.exit(0 if success else 1)
