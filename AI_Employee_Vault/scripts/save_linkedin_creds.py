"""Save LinkedIn credentials"""
import json
from pathlib import Path

vault_path = Path(__file__).parent.parent
credentials_dir = vault_path / "credentials"
credentials_dir.mkdir(parents=True, exist_ok=True)

creds = {
    "email": "mygamingchanal786@gmail.com",
    "password": "mygamingchanal@linkedin.com"
}

credentials_file = credentials_dir / "linkedin_credentials.json"
credentials_file.write_text(json.dumps(creds, indent=2))

print("LinkedIn credentials saved successfully!")
print(f"Saved to: {credentials_file}")
