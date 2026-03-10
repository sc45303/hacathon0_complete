"""
LinkedIn Cookie Saver
Login once with 2FA, save cookies, reuse forever
"""

import asyncio
import json
from pathlib import Path
from playwright.async_api import async_playwright


async def save_linkedin_cookies():
    """Open browser, login manually with 2FA, save cookies."""
    
    print("=" * 70)
    print("LINKEDIN COOKIE SAVER - Solve 2FA Forever")
    print("=" * 70)
    print()
    print("INSTRUCTIONS:")
    print("1. A browser window will open")
    print("2. Login to LinkedIn (enter email, password, and 2FA code)")
    print("3. Wait for your feed/homepage to load")
    print("4. Come back here and press ENTER")
    print("5. Cookies will be saved for future use")
    print()
    print("This only needs to be done ONCE (cookies last 30 days)")
    print("=" * 70)
    print()
    
    async with async_playwright() as p:
        # Launch browser (visible so you can login)
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        
        # Go to LinkedIn login
        print("\n[1/4] Opening LinkedIn login page...")
        await page.goto("https://www.linkedin.com/login")
        
        # Wait for user to login
        input("\n[2/4] >>> LOGIN NOW (enter email, password, 2FA) <<<\n        Press ENTER here after you see your LinkedIn feed...")
        
        # Verify we're logged in
        print("[3/4] Checking login status...")
        
        # Check if we're on feed page
        current_url = page.url
        if "feed" in current_url or "mynetwork" in current_url:
            print("        ✅ Login successful!")
        else:
            print(f"        ⚠️  Still on: {current_url}")
            print("        Please complete login and press ENTER again...")
            input("        Press ENTER when ready...")
        
        # Get cookies
        print("[4/4] Saving cookies...")
        cookies = await context.cookies()
        
        # Save to file
        vault_path = Path(__file__).parent.parent
        cookies_file = vault_path / "credentials" / "linkedin_cookies.json"
        
        from datetime import datetime
        data = {
            "cookies": cookies,
            "saved_at": datetime.now().isoformat(),
            "expires_in": "30 days",
            "account_info": {
                "url": page.url,
                "cookie_count": len(cookies)
            }
        }
        
        with open(cookies_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        
        print()
        print("=" * 70)
        print("✅ SUCCESS!")
        print("=" * 70)
        print(f"📁 Saved to: {cookies_file}")
        print(f"🍪 Cookies saved: {len(cookies)}")
        print(f"⏰ Valid for: 30 days")
        print()
        print("NEXT TIME:")
        print("  - Posting will work WITHOUT 2FA")
        print("  - Cookies will be reused automatically")
        print("  - Only re-run this script when cookies expire (30 days)")
        print("=" * 70)
        
        await browser.close()


if __name__ == "__main__":
    try:
        asyncio.run(save_linkedin_cookies())
    except KeyboardInterrupt:
        print("\n\n❌ Cancelled by user")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        print("\nMake sure Playwright is installed:")
        print("  pip install playwright")
        print("  playwright install")
