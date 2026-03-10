"""
LinkedIn Authentication Module
Handles LinkedIn login and session management using Playwright
"""

import json
import asyncio
from pathlib import Path
from typing import Optional, Dict
from playwright.async_api import async_playwright, Browser, Page, BrowserContext


class LinkedInAuth:
    """LinkedIn authentication and session management."""

    def __init__(self, credentials_path: str, vault_path: str):
        self.credentials_path = Path(credentials_path)
        self.vault_path = Path(vault_path)
        self.session_dir = self.vault_path / "linkedin" / "sessions"
        self.session_dir.mkdir(parents=True, exist_ok=True)

        self.credentials = self._load_credentials()
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None

    def _load_credentials(self) -> Dict:
        """Load LinkedIn credentials from config file."""
        if self.credentials_path.exists():
            with open(self.credentials_path, "r", encoding="utf-8") as f:
                return json.load(f)
        else:
            raise FileNotFoundError(
                f"LinkedIn credentials not found at {self.credentials_path}"
            )

    async def login(self, headless: bool = True) -> bool:
        """
        Login to LinkedIn.

        Args:
            headless: Run browser in headless mode

        Returns:
            True if login successful
        """
        try:
            playwright = await async_playwright().start()

            # Launch browser
            self.browser = await playwright.chromium.launch(
                headless=headless,
                args=[
                    "--disable-blink-features=AutomationControlled",
                    "--no-sandbox"
                ]
            )

            # Create context with realistic user agent
            self.context = await self.browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                viewport={"width": 1920, "height": 1080},
                locale="en-US",
                timezone_id="America/New_York"
            )

            self.page = await self.context.new_page()

            # Check for existing session
            session_file = self.session_dir / "session.json"
            if session_file.exists():
                # Load existing session cookies
                with open(session_file, "r", encoding="utf-8") as f:
                    cookies = json.load(f)
                await self.context.add_cookies(cookies)

                # Verify session is still valid
                await self.page.goto("https://www.linkedin.com/feed/", wait_until="networkidle")
                if "feed" in self.page.url:
                    return True

            # Perform login
            await self.page.goto("https://www.linkedin.com/login")

            # Wait for login form
            await self.page.wait_for_selector("#username", timeout=10000)

            # Enter credentials
            await self.page.fill("#username", self.credentials.get("email", ""))
            await self.page.fill("#password", self.credentials.get("password", ""))

            # Click submit
            await self.page.click('button[type="submit"]')

            # Wait for navigation
            await self.page.wait_for_load_state("networkidle")

            # Check if login successful
            if "feed" in self.page.url or "mynetwork" in self.page.url:
                # Save session cookies
                cookies = await self.context.cookies()
                with open(session_file, "w", encoding="utf-8") as f:
                    json.dump(cookies, f, indent=2)
                return True
            else:
                return False

        except Exception as e:
            print(f"Login error: {e}")
            return False

    async def is_logged_in(self) -> bool:
        """Check if currently logged in."""
        if not self.page:
            return False

        try:
            await self.page.goto("https://www.linkedin.com/feed/", wait_until="networkidle", timeout=10000)
            return "feed" in self.page.url
        except:
            return False

    async def logout(self):
        """Logout and cleanup."""
        if self.browser:
            await self.browser.close()
            self.browser = None
            self.context = None
            self.page = None

    async def get_page(self) -> Optional[Page]:
        """Get current page or create new one."""
        if not self.page:
            if not self.context:
                return None
            self.page = await self.context.new_page()
        return self.page
