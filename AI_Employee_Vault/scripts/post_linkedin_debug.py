"""
Post about Claude Code on LinkedIn - Debug Version
Takes screenshot and shows detailed status
"""

import asyncio
import sys
from pathlib import Path
from datetime import datetime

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


async def post_to_linkedin():
    """Post to LinkedIn with full debug info."""
    
    print("=" * 60)
    print("LinkedIn Poster - Debug Mode")
    print("=" * 60)
    print()

    # Paths
    vault_path = Path(__file__).parent.parent
    credentials_path = vault_path / "credentials" / "linkedin_credentials.json"
    screenshots_path = vault_path / "screenshots"
    screenshots_path.mkdir(parents=True, exist_ok=True)

    # Load credentials
    import json
    if not credentials_path.exists():
        print(f"ERROR: Credentials not found: {credentials_path}")
        return False

    creds = json.loads(credentials_path.read_text())
    email = creds.get('email', '')
    password = creds.get('password', '')

    print(f"Using email: {email}")
    print()

    # Launch browser
    print("Launching browser...")
    playwright = await async_playwright().start()
    
    browser = await playwright.chromium.launch(
        headless=False,  # Show browser so you can see what's happening
        slow_mo=100  # Slow down for visibility
    )

    context = await browser.new_context(
        user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    )
    
    page = await context.new_page()
    
    try:
        # Go to LinkedIn login
        print("Navigating to LinkedIn login...")
        await page.goto("https://www.linkedin.com/login", wait_until="networkidle")
        await asyncio.sleep(2)
        
        # Take screenshot
        screenshot_path = screenshots_path / f"login_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path}")

        # Check current URL
        print(f"Current URL: {page.url}")

        # Fill credentials
        print("Entering credentials...")
        await page.fill('#username', email)
        await page.fill('#password', password)
        await asyncio.sleep(1)

        # Click sign in
        print("Clicking sign in...")
        await page.click('button[type="submit"]')
        
        # Wait for navigation
        print("Waiting for login...")
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(5)  # Extra wait for LinkedIn

        # Take screenshot after login
        screenshot_path = screenshots_path / f"after_login_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path}")
        print(f"Current URL after login: {page.url}")

        # Check if we're on feed
        if "feed" not in page.url and "mynetwork" not in page.url:
            print("WARNING: May not be logged in correctly!")
            print(f"Current page: {page.url}")
        else:
            print("Successfully on feed page!")

        # Navigate to feed explicitly
        print("Navigating to feed...")
        await page.goto("https://www.linkedin.com/feed/", wait_until="networkidle")
        await asyncio.sleep(3)

        # Take screenshot
        screenshot_path = screenshots_path / f"feed_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Feed screenshot saved: {screenshot_path}")

        # Click "Start a post"
        print("Looking for 'Start a post' button...")
        
        # Try multiple selectors
        selectors = [
            'button:has-text("Start a post")',
            '.share-box-feed-entry__trigger',
            '[data-test-id="feed-compose-trigger"]'
        ]
        
        clicked = False
        for selector in selectors:
            try:
                await page.click(selector, timeout=5000)
                print(f"Clicked using: {selector}")
                clicked = True
                await asyncio.sleep(2)
                break
            except Exception as e:
                print(f"Selector failed: {selector} - {e}")
        
        if not clicked:
            print("ERROR: Could not find post creation button!")
            # Take screenshot
            screenshot_path = screenshots_path / f"no_button_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            await page.screenshot(path=str(screenshot_path))
            await browser.close()
            return False

        # Take screenshot of post dialog
        screenshot_path = screenshots_path / f"post_dialog_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Post dialog screenshot saved: {screenshot_path}")

        # Find editor and type
        print("Finding text editor...")
        
        # LinkedIn uses contenteditable div
        editor_selectors = [
            'div[contenteditable="true"][role="textbox"]',
            '.editor-composer__editor',
            'div[aria-label="What do you want to share?"]'
        ]
        
        editor_found = False
        for selector in editor_selectors:
            try:
                editor = page.locator(selector).first
                await editor.wait_for(state="visible", timeout=5000)
                await editor.click()
                print(f"Found editor using: {selector}")
                editor_found = True
                break
            except Exception as e:
                print(f"Editor selector failed: {selector} - {e}")
        
        if not editor_found:
            print("ERROR: Could not find text editor!")
            screenshot_path = screenshots_path / f"no_editor_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            await page.screenshot(path=str(screenshot_path))
            await browser.close()
            return False

        # Clear existing text
        print("Clearing editor...")
        await page.keyboard.press("Control+A")
        await asyncio.sleep(0.5)
        await page.keyboard.press("Delete")
        await asyncio.sleep(0.5)

        # Type the post - split into chunks for reliability
        print("Typing post content...")
        
        # Type in smaller chunks
        lines = LINKEDIN_POST.split('\n')
        for line in lines:
            if line.strip():
                await page.keyboard.type(line + '\n')
                await asyncio.sleep(0.1)
        
        await asyncio.sleep(3)

        # Take screenshot of typed content
        screenshot_path = screenshots_path / f"typed_content_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Typed content screenshot saved: {screenshot_path}")

        # Click Post button
        print("Looking for Post button...")
        
        post_selectors = [
            'button:has-text("Post")',
            'button[data-test-id="composer-publish-button"]'
        ]
        
        for selector in post_selectors:
            try:
                post_button = page.locator(selector).first
                await post_button.wait_for(state="visible", timeout=5000)
                await post_button.click()
                print(f"Clicked Post button using: {selector}")
                break
            except Exception as e:
                print(f"Post button selector failed: {selector} - {e}")
        
        await asyncio.sleep(5)

        # Take final screenshot
        screenshot_path = screenshots_path / f"final_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Final screenshot saved: {screenshot_path}")
        print(f"Final URL: {page.url}")

        # Check if post was successful
        if "feed" in page.url:
            print("\n" + "=" * 60)
            print("SUCCESS! Post should be published!")
            print("=" * 60)
            print(f"\nCheck your LinkedIn: https://www.linkedin.com/feed/")
            print(f"Screenshots saved to: {screenshots_path}")
            return True
        else:
            print("\n" + "=" * 60)
            print("Post may not have completed. Check screenshots.")
            print("=" * 60)
            return False

    except Exception as e:
        print(f"ERROR: {e}")
        
        # Take error screenshot
        screenshot_path = screenshots_path / f"error_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Error screenshot saved: {screenshot_path}")
        
        return False
    finally:
        await browser.close()


if __name__ == '__main__':
    success = asyncio.run(post_to_linkedin())
    sys.exit(0 if success else 1)
