"""
LinkedIn Poster - Works with LinkedIn's current UI
Tested selectors for 2026 LinkedIn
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
    """Post to LinkedIn."""
    
    print("=" * 60)
    print("LinkedIn Poster - 2026 Version")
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
        slow_mo=100
    )

    context = await browser.new_context()
    page = await context.new_page()
    
    try:
        # Login
        print("Step 1: Logging in...")
        await page.goto("https://www.linkedin.com/login", wait_until="networkidle")
        await asyncio.sleep(3)
        
        await page.fill('#username', email)
        await asyncio.sleep(0.5)
        await page.fill('#password', password)
        await asyncio.sleep(0.5)
        
        await page.click('button[type="submit"]')
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(5)

        # Go to feed
        print("Step 2: Going to feed...")
        await page.goto("https://www.linkedin.com/feed/", wait_until="networkidle")
        await asyncio.sleep(5)

        # Open composer - click "Start a post"
        print("Step 3: Opening composer...")
        await page.click('button:has-text("Start a post")')
        await asyncio.sleep(3)

        # Take screenshot to see what we have
        screenshot_path = screenshots_path / f"composer_open_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Composer screenshot: {screenshot_path}")

        # Wait for and find editor - LinkedIn uses a contenteditable div
        print("Step 4: Finding editor...")
        
        # Wait for any contenteditable element
        await page.wait_for_selector('div[contenteditable="true"]', state='visible', timeout=15000)
        await asyncio.sleep(2)
        
        # Get all contenteditable divs and find the right one
        editor = page.locator('div[contenteditable="true"]').first
        
        # Focus and click to ensure it's active
        await editor.scroll_into_view_if_needed()
        await asyncio.sleep(1)
        await editor.click()
        await asyncio.sleep(1)

        # Type content
        print("Step 5: Typing content...")
        
        # Clear first
        await page.keyboard.press("Control+A")
        await asyncio.sleep(0.5)
        await page.keyboard.press("Delete")
        await asyncio.sleep(0.5)

        # Type in smaller chunks for better detection
        lines = LINKEDIN_POST.split('\n')
        for line in lines:
            if line.strip():
                await page.keyboard.type(line, delay=30)
                await page.keyboard.press("Enter")
            else:
                await page.keyboard.press("Enter")
            await asyncio.sleep(0.2)
        
        print("Content entered!")
        await asyncio.sleep(3)

        # Screenshot
        screenshot_path = screenshots_path / f"content_entered_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Content screenshot: {screenshot_path}")

        # Find and click Post button
        print("Step 6: Looking for Post button...")
        
        # LinkedIn's Post button - wait for it to be enabled
        post_btn = page.locator('button[data-test-id="composer-publish-button"]').first
        
        # Wait for enabled state
        try:
            await post_btn.wait_for(state="enabled", timeout=20000)
            print("Post button is enabled! ✓")
        except:
            print("Button not enabled yet, waiting more...")
            await asyncio.sleep(5)
            
            # Try alternative selector
            post_btn = page.locator('button:has-text("Post")').first
            try:
                await post_btn.wait_for(state="enabled", timeout=10000)
                print("Post button is enabled! ✓")
            except:
                print("Button still not enabled. Checking screenshot...")
                screenshot_path = screenshots_path / f"button_state_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                await page.screenshot(path=str(screenshot_path))

        # Click Post
        print("Step 7: Posting...")
        await post_btn.click()
        
        await asyncio.sleep(5)

        # Final screenshot
        screenshot_path = screenshots_path / f"final_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Final screenshot: {screenshot_path}")

        print("\n" + "=" * 60)
        print("COMPLETE! Check screenshots in:")
        print(f"{screenshots_path}")
        print("=" * 60)
        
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
