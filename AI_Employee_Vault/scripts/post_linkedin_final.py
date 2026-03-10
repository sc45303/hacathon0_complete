"""
LinkedIn Poster - Final Working Version
Uses proper waits and multiple selector strategies
"""

import asyncio
import sys
from pathlib import Path
from datetime import datetime
import json

try:
    from playwright.async_api import async_playwright
except ImportError:
    print("Installing playwright...")
    import os
    os.system('pip install playwright')
    os.system('playwright install chromium')
    from playwright.async_api import async_playwright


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
    """Post to LinkedIn with robust error handling."""
    
    print("=" * 60)
    print("LinkedIn Poster - Final Version")
    print("=" * 60)
    print()

    vault_path = Path(__file__).parent.parent
    credentials_path = vault_path / "credentials" / "linkedin_credentials.json"
    screenshots_path = vault_path / "screenshots"
    screenshots_path.mkdir(parents=True, exist_ok=True)

    if not credentials_path.exists():
        print(f"ERROR: Credentials not found: {credentials_path}")
        return False

    creds = json.loads(credentials_path.read_text())
    email = creds.get('email', '')
    password = creds.get('password', '')

    print(f"Using email: {email}")
    print()

    playwright = await async_playwright().start()
    
    browser = await playwright.chromium.launch(
        headless=False,
        slow_mo=100  # Slower for better visibility
    )

    context = await browser.new_context()
    page = await context.new_page()
    
    try:
        # Login
        print("Step 1: Logging in to LinkedIn...")
        await page.goto("https://www.linkedin.com/login", wait_until="networkidle")
        await asyncio.sleep(3)
        
        # Fill credentials slowly
        await page.fill('#username', email)
        await asyncio.sleep(0.5)
        await page.fill('#password', password)
        await asyncio.sleep(0.5)
        
        print("Clicking sign in...")
        await page.click('button[type="submit"]')
        
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(5)  # Extra wait for LinkedIn JS

        # Navigate to feed
        print("Step 2: Navigating to feed...")
        await page.goto("https://www.linkedin.com/feed/", wait_until="networkidle")
        await asyncio.sleep(5)  # Wait for feed to fully load

        # Take screenshot
        screenshot_path = screenshots_path / f"feed_ready_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Feed screenshot: {screenshot_path}")

        # Open composer
        print("Step 3: Opening post composer...")
        
        # Try multiple selectors for "Start a post" button
        post_button_selectors = [
            'button:has-text("Start a post")',
            '.share-box-feed-entry__trigger',
            '[data-test-id="feed-compose-trigger"]',
        ]
        
        composer_opened = False
        for selector in post_button_selectors:
            try:
                print(f"Trying selector: {selector}")
                await page.click(selector, timeout=8000)
                composer_opened = True
                print(f"Success with: {selector}")
                await asyncio.sleep(3)
                break
            except Exception as e:
                print(f"Failed: {selector} - {e}")
        
        if not composer_opened:
            print("ERROR: Could not open composer!")
            return False

        # Wait for modal and find editor
        print("Step 4: Finding text editor...")
        
        # Wait for modal to be visible
        await page.wait_for_selector('.share-box-feed-entry', state='visible', timeout=10000)
        await asyncio.sleep(2)

        # Multiple editor selectors
        editor_selectors = [
            'div[contenteditable="true"][role="textbox"]',
            '.editor-composer__editor',
            'div[aria-label="What do you want to share?"]',
        ]
        
        editor = None
        for selector in editor_selectors:
            try:
                print(f"Trying editor: {selector}")
                editor = page.locator(selector).first
                await editor.wait_for(state="visible", timeout=5000)
                await editor.focus()
                await asyncio.sleep(1)
                print(f"Found editor: {selector}")
                break
            except Exception as e:
                print(f"Editor not found: {selector} - {e}")
        
        if not editor:
            print("ERROR: Could not find editor!")
            return False

        # Method: Type slowly character by character
        print("Step 5: Typing post content (this will take a moment)...")
        
        # Clear any existing text first
        await page.keyboard.press("Control+A")
        await asyncio.sleep(0.5)
        await page.keyboard.press("Delete")
        await asyncio.sleep(0.5)

        # Type in chunks to trigger LinkedIn's input detection
        chunk_size = 50
        for i in range(0, len(LINKEDIN_POST), chunk_size):
            chunk = LINKEDIN_POST[i:i+chunk_size]
            await page.keyboard.type(chunk, delay=20)
            await asyncio.sleep(0.1)
        
        print("Content typed!")
        await asyncio.sleep(3)

        # Screenshot after typing
        screenshot_path = screenshots_path / f"content_typed_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Typed content screenshot: {screenshot_path}")

        # Check Post button
        print("Step 6: Checking Post button...")
        submit_button = page.locator('button:has-text("Post")').first
        
        # Wait for button to be enabled
        try:
            await submit_button.wait_for(state="enabled", timeout=15000)
            print("Post button is ENABLED! ✓")
        except Exception as e:
            print(f"Post button still disabled: {e}")
            print("Waiting more time...")
            await asyncio.sleep(5)
            
            # Try clicking editor and then checking again
            await editor.focus()
            await asyncio.sleep(1)
            
            try:
                await submit_button.wait_for(state="enabled", timeout=5000)
                print("Post button is now ENABLED! ✓")
            except:
                print("Button still disabled. Taking screenshot...")
                screenshot_path = screenshots_path / f"button_disabled_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                await page.screenshot(path=str(screenshot_path))
                # Force click anyway
                print("Will try to click anyway...")

        # Click Post
        print("Step 7: Clicking Post button...")
        await submit_button.click()
        
        await asyncio.sleep(5)

        # Final screenshot
        screenshot_path = screenshots_path / f"posted_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Final screenshot: {screenshot_path}")

        print("\n" + "=" * 60)
        print("DONE! Check the screenshots to verify the post!")
        print("=" * 60)
        print(f"\nScreenshots folder: {screenshots_path}")
        
        return True

    except Exception as e:
        print(f"ERROR: {e}")
        
        screenshot_path = screenshots_path / f"error_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Error screenshot: {screenshot_path}")
        
        return False
    finally:
        await browser.close()


if __name__ == '__main__':
    success = asyncio.run(post_to_linkedin())
    sys.exit(0 if success else 1)
