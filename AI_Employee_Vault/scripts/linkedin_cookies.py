"""
LinkedIn Cookie-Based Authentication
Saves browser session to avoid repeated logins and 2FA
"""

import json
from pathlib import Path
from datetime import datetime


def save_linkedin_cookies(cookies: list, save_path: str):
    """Save LinkedIn cookies after successful login."""
    
    save_file = Path(save_path)
    save_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Save cookies with metadata
    data = {
        "cookies": cookies,
        "saved_at": datetime.now().isoformat(),
        "expires": "30 days"
    }
    
    with open(save_file, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"[LINKEDIN] Cookies saved to: {save_file}")


def load_linkedin_cookies(load_path: str) -> list:
    """Load saved LinkedIn cookies."""
    
    save_file = Path(load_path)
    
    if not save_file.exists():
        print("[LINKEDIN] No saved cookies found")
        return []
    
    try:
        with open(save_file, 'r') as f:
            data = json.load(f)
        
        # Check if cookies are still valid (30 days)
        saved_at = datetime.fromisoformat(data['saved_at'])
        days_old = (datetime.now() - saved_at).days
        
        if days_old > 30:
            print(f"[LINKEDIN] Cookies expired ({days_old} days old)")
            return []
        
        print(f"[LINKEDIN] Loaded cookies (saved {days_old} days ago)")
        return data['cookies']
        
    except Exception as e:
        print(f"[LINKEDIN] Error loading cookies: {e}")
        return []


if __name__ == "__main__":
    # Test cookie loading
    vault_path = Path(__file__).parent.parent
    cookies = load_linkedin_cookies(str(vault_path / "credentials" / "linkedin_cookies.json"))
    
    if cookies:
        print(f"✅ Loaded {len(cookies)} cookies")
    else:
        print("❌ No valid cookies - will need to login with 2FA")
