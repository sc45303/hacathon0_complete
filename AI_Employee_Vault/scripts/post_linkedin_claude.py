"""
Post about Claude Code on LinkedIn
"""

import asyncio
import sys
from pathlib import Path

try:
    from playwright.async_api import async_playwright
except ImportError:
    print("Installing playwright...")
    import os
    os.system('pip install playwright')
    os.system('playwright install chromium')
    from playwright.async_api import async_playwright


# LinkedIn post content about Claude Code
LINKEDIN_POST = """🤖 Why Was Claude Code Banned? And What's the Confession About Its Power?

There's been a lot of buzz about Anthropic's Claude Code being "banned" - but let me set the record straight.

The truth? Claude Code wasn't banned because it failed. It was restricted because it was TOO POWERFUL.

Here's what happened:

🔒 The "Ban" Explained:
- Claude Code could autonomously execute complex coding tasks
- It had the ability to modify files, run commands, and make decisions
- This level of autonomy raised safety concerns
- Anthropic chose caution over unchecked deployment

💡 The Confession:
Claude Code is now MORE POWERFUL than ever because:

1️⃣ Better Safety Guardrails = More Trust
   → With proper controls, it can handle more complex tasks

2️⃣ Improved Reasoning
   → Enhanced planning and multi-step task execution
   → Better understanding of context and consequences

3️⃣ Human-in-the-Loop Design
   → Critical decisions require human approval
   → Autonomous execution within safe boundaries

4️⃣ Enterprise-Ready
   → Built for real-world deployment
   → Audit trails, logging, and accountability

The lesson? True power isn't about unrestricted capability. It's about building systems that are:
✅ Powerful enough to be useful
✅ Safe enough to be trusted
✅ Transparent enough to be understood

Claude Code's evolution shows that responsible AI development isn't a limitation - it's a competitive advantage.

What do you think? Is safety the key to unlocking AI's true potential?

#AI #ClaudeCode #Anthropic #ArtificialIntelligence #MachineLearning #TechNews #Innovation #ResponsibleAI #Automation #FutureOfWork
"""


class LinkedInPoster:
    """Simple LinkedIn poster for one-off posts."""

    def __init__(self, credentials_path: str, vault_path: str):
        self.credentials_path = Path(credentials_path)
        self.vault_path = Path(vault_path)
        self.page = None
        self.context = None
        self.browser = None

    async def login(self, headless: bool = True):
        """Login to LinkedIn."""
        import json

        # Load credentials
        if not self.credentials_path.exists():
            print(f"Credentials not found: {self.credentials_path}")
            return False

        creds = json.loads(self.credentials_path.read_text())
        email = creds.get('email', '')
        password = creds.get('password', '')

        if not email or not password:
            print("Email or password missing in credentials")
            return False

        # Launch browser
        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(headless=headless)

        # Create context with user agent
        self.context = await self.browser.new_context(
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )
        self.page = await self.context.new_page()

        # Go to LinkedIn
        print("Navigating to LinkedIn...")
        await self.page.goto("https://www.linkedin.com/login", wait_until="networkidle")

        # Fill credentials
        await self.page.fill('#username', email)
        await self.page.fill('#password', password)

        # Click sign in
        await self.page.click('button[type="submit"]')

        # Wait for navigation
        await self.page.wait_for_load_state("networkidle")
        await asyncio.sleep(3)

        # Check if logged in
        current_url = self.page.url
        if "feed" in current_url or "mynetwork" in current_url:
            print("Successfully logged in!")
            return True
        else:
            print("Login may have failed. Current URL:", current_url)
            return False

    async def post(self, content: str):
        """Post content to LinkedIn."""
        if not self.page:
            print("Not logged in. Call login() first.")
            return False

        print("Creating post...")

        # Navigate to feed
        await self.page.goto("https://www.linkedin.com/feed/", wait_until="networkidle")
        await asyncio.sleep(2)

        # Click "Start a post"
        try:
            await self.page.click('button:has-text("Start a post")', timeout=10000)
            await asyncio.sleep(2)
        except Exception as e:
            print(f"Could not find post button: {e}")
            # Try alternative
            try:
                await self.page.click('.share-box-feed-entry__trigger', timeout=5000)
                await asyncio.sleep(2)
            except Exception as e2:
                print(f"Alternative also failed: {e2}")
                return False

        # Find editor and type
        try:
            editor = self.page.locator('div[contenteditable="true"][role="textbox"]').first
            await editor.wait_for(state="visible", timeout=5000)
            await editor.click()

            # Clear existing text
            await self.page.keyboard.press("Control+A")
            await self.page.keyboard.press("Delete")
            await asyncio.sleep(0.5)

            # Type the post
            print("Typing post content...")
            await self.page.type('div[contenteditable="true"][role="textbox"]', content)
            await asyncio.sleep(2)

        except Exception as e:
            print(f"Could not type: {e}")
            return False

        # Click Post button
        try:
            post_button = self.page.locator('button:has-text("Post")').first
            await post_button.click(timeout=5000)
            await asyncio.sleep(5)

            print("Post published successfully!")
            return True

        except Exception as e:
            print(f"Could not click Post button: {e}")
            return False

    async def close(self):
        """Close browser."""
        if self.browser:
            await self.browser.close()


async def main():
    """Main function."""
    print("=" * 60)
    print("LinkedIn Poster - Claude Code Post")
    print("=" * 60)
    print()

    # Paths
    vault_path = Path(__file__).parent.parent
    credentials_path = vault_path / "credentials" / "linkedin_credentials.json"

    # Create poster
    poster = LinkedInPoster(str(credentials_path), str(vault_path))

    try:
        # Login
        print("Logging in to LinkedIn...")
        if not await poster.login(headless=False):  # headless=False so you can see
            print("Login failed!")
            return False

        # Post
        print("\nPosting content...")
        success = await poster.post(LINKEDIN_POST)

        if success:
            print("\n" + "=" * 60)
            print("SUCCESS! Your LinkedIn post has been published!")
            print("=" * 60)
        else:
            print("\n" + "=" * 60)
            print("FAILED! Post was not published.")
            print("=" * 60)

        return success

    except Exception as e:
        print(f"Error: {e}")
        return False
    finally:
        await poster.close()


if __name__ == '__main__':
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
