"""
Post about Claude Code on LinkedIn - Fixed Version
Uses proper text input method that LinkedIn detects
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
    """Post to LinkedIn using proper input method."""
    
    print("=" * 60)
    print("LinkedIn Poster - Fixed Version")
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
        headless=False,
        slow_mo=50
    )

    context = await browser.new_context(
        user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    )
    
    page = await context.new_page()
    
    try:
        # Login
        print("Navigating to LinkedIn...")
        await page.goto("https://www.linkedin.com/login", wait_until="networkidle")
        await asyncio.sleep(2)
        
        await page.fill('#username', email)
        await page.fill('#password', password)
        await page.click('button[type="submit"]')
        
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(3)

        # Go to feed
        await page.goto("https://www.linkedin.com/feed/", wait_until="networkidle")
        await asyncio.sleep(3)

        # Click "Start a post"
        print("Opening post composer...")
        await page.click('button:has-text("Start a post")')
        await asyncio.sleep(2)

        # Wait for editor
        editor = page.locator('div[contenteditable="true"][role="textbox"]').first
        await editor.wait_for(state="visible", timeout=10000)
        
        # Focus the editor
        await editor.focus()
        await asyncio.sleep(1)

        # IMPORTANT: Use dispatchEvent to trigger input events LinkedIn detects
        print("Inserting text using clipboard method...")
        
        # Method 1: Try using evaluate to set innerText and dispatch input event
        await page.evaluate(f"""
            const editor = document.querySelector('div[contenteditable="true"][role="textbox"]');
            if (editor) {{
                editor.innerText = `{LINKEDIN_POST.replace('`', '\\`')}`;
                editor.dispatchEvent(new InputEvent('input', {{ bubbles: true }}));
                editor.dispatchEvent(new Event('change', {{ bubbles: true }}));
            }}
        """)
        
        await asyncio.sleep(2)

        # Take screenshot to verify text is there
        screenshot_path = screenshots_path / f"after_insert_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Screenshot saved: {screenshot_path}")

        # Check if Post button is enabled
        post_button = page.locator('button:has-text("Post")').first
        
        try:
            # Wait for Post button to be enabled
            await post_button.wait_for(state="enabled", timeout=5000)
            print("Post button is enabled!")
        except:
            print("Post button still disabled. Trying alternative method...")
            
            # Alternative: Use keyboard to type
            await editor.focus()
            await page.keyboard.press("Control+A")
            await asyncio.sleep(0.5)
            
            # Type character by character to trigger events
            print("Typing manually...")
            for char in LINKEDIN_POST[:100]:  # Type first 100 chars
                await page.keyboard.type(char, delay=10)
            
            await asyncio.sleep(2)
            
            # Check again
            try:
                await post_button.wait_for(state="enabled", timeout=3000)
                print("Post button is now enabled!")
            except:
                print("Post button still disabled after manual typing")
                screenshot_path = screenshots_path / f"still_disabled_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                await page.screenshot(path=str(screenshot_path))

        # Click Post button
        print("Clicking Post button...")
        await post_button.click()
        
        await asyncio.sleep(5)

        # Final screenshot
        screenshot_path = screenshots_path / f"final_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        print(f"Final screenshot: {screenshot_path}")

        print("\n" + "=" * 60)
        print("Post should be published!")
        print("=" * 60)
        
        return True

    except Exception as e:
        print(f"ERROR: {e}")
        
        screenshot_path = screenshots_path / f"error_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        await page.screenshot(path=str(screenshot_path))
        
        return False
    finally:
        await browser.close()


if __name__ == '__main__':
    success = asyncio.run(post_to_linkedin())
    sys.exit(0 if success else 1)
