"""
LinkedIn Post Helper - Opens LinkedIn with post content ready to paste
This is the most reliable method - LinkedIn detects human input 100%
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


async def open_linkedin_for_post():
    """Open LinkedIn and prepare for manual posting."""
    
    print("=" * 60)
    print("LinkedIn Post Helper")
    print("=" * 60)
    print()

    vault_path = Path(__file__).parent.parent
    credentials_path = vault_path / "credentials" / "linkedin_credentials.json"

    if not credentials_path.exists():
        print(f"ERROR: Credentials not found: {credentials_path}")
        return False

    creds = json.loads(credentials_path.read_text())
    email = creds.get('email', '')
    password = creds.get('password', '')

    # Save post content to a file for easy copying
    post_file = vault_path / "linkedin_post_content.txt"
    post_file.write_text(LINKEDIN_POST, encoding='utf-8')
    
    print("STEP 1: Post content saved to:")
    print(f"        {post_file}")
    print()
    print("STEP 2: Opening LinkedIn in browser...")
    print()

    playwright = await async_playwright().start()
    
    browser = await playwright.chromium.launch(
        headless=False,
    )

    context = await browser.new_context()
    page = await context.new_page()
    
    try:
        # Login
        print("Logging in to LinkedIn...")
        await page.goto("https://www.linkedin.com/login", wait_until="networkidle")
        await asyncio.sleep(2)
        
        await page.fill('#username', email)
        await page.fill('#password', password)
        await page.click('button[type="submit"]')
        
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(3)

        # Go to feed
        print("Navigating to feed...")
        await page.goto("https://www.linkedin.com/feed/", wait_until="networkidle")
        await asyncio.sleep(3)

        print()
        print("=" * 60)
        print("READY TO POST!")
        print("=" * 60)
        print()
        print("INSTRUCTIONS:")
        print("1. Click 'Start a post' button in the browser")
        print("2. Open the file: linkedin_post_content.txt")
        print(f"   {post_file}")
        print("3. Copy the content (Ctrl+A, Ctrl+C)")
        print("4. Paste into LinkedIn post box (Ctrl+V)")
        print("5. Click 'Post'")
        print()
        print("The browser will stay open for 5 minutes.")
        print("Close it when you're done posting!")
        print()

        # Keep browser open for 5 minutes
        for i in range(300, 0, -1):
            await asyncio.sleep(1)
            if i % 30 == 0:
                print(f"Browser will close in {i} seconds...")

        return True

    except Exception as e:
        print(f"ERROR: {e}")
        return False
    finally:
        await browser.close()
        print("Browser closed.")


if __name__ == '__main__':
    success = asyncio.run(open_linkedin_for_post())
    sys.exit(0 if success else 1)
