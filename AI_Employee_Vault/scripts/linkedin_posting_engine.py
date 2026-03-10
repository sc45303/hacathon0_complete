"""
LinkedIn Posting Engine
Handles the actual posting to LinkedIn with safety and rate limiting
"""

import asyncio
import random
import json
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict
from playwright.async_api import async_playwright, Browser, Page, BrowserContext

from linkedin_logger import LinkedInLogger
from linkedin_auth import LinkedInAuth


class LinkedInPostingEngine:
    """Post content to LinkedIn with safety measures."""

    def __init__(self, vault_path: str, config_path: str, credentials_path: str):
        self.vault_path = Path(vault_path)
        self.config_path = Path(config_path)
        self.credentials_path = Path(credentials_path)

        self.logger = LinkedInLogger(vault_path)
        self.auth = LinkedInAuth(credentials_path, vault_path)

        self.config = self._load_config()
        self.posted_dir = self.vault_path / "linkedin" / "posted_archive"
        self.posted_dir.mkdir(parents=True, exist_ok=True)

    def _load_config(self) -> Dict:
        """Load configuration."""
        if self.config_path.exists():
            with open(self.config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    async def _human_delay(self, min_seconds: int = 2, max_seconds: int = 5):
        """Add human-like delay."""
        delay = random.uniform(min_seconds, max_seconds)
        await asyncio.sleep(delay)

    async def _simulate_typing(self, text: str, element_selector: str):
        """Simulate human typing."""
        if not self.auth.page:
            return

        # Type in chunks with delays
        chunk_size = random.randint(3, 10)
        for i in range(0, len(text), chunk_size):
            chunk = text[i:i + chunk_size]
            await self.auth.page.type(element_selector, chunk)
            await self._human_delay(0.05, 0.2)

    async def post(self, post_content: str, post_metadata: Optional[Dict] = None) -> bool:
        """
        Post content to LinkedIn.

        Args:
            post_content: The post text content
            post_metadata: Optional metadata about the post

        Returns:
            True if post successful
        """
        safety_config = self.config.get("safety", {})
        rate_config = self.config.get("linkedin", {}).get("rate_limiting", {})

        dry_run = safety_config.get("dry_run", False)
        max_retries = safety_config.get("max_retries", 3)

        if dry_run:
            self.logger.info("[DRY RUN] Would post to LinkedIn")
            self.logger.log_post(post_content, "dry_run")
            return True

        for attempt in range(max_retries):
            try:
                # Ensure logged in
                if not await self.auth.is_logged_in():
                    self.logger.info("Logging in to LinkedIn...")
                    if not await self.auth.login(headless=True):
                        self.logger.error("Failed to login")
                        continue

                # Navigate to feed
                page = await self.auth.get_page()
                if not page:
                    self.logger.error("No page available")
                    return False

                await page.goto("https://www.linkedin.com/feed/", wait_until="networkidle")
                await self._human_delay(2, 4)

                # Find and click the post creation box
                try:
                    # Click on "Start a post"
                    start_post_btn = page.locator('button:has-text("Start a post")').first
                    await start_post_btn.click(timeout=5000)
                    await self._human_delay(1, 2)
                except Exception as e:
                    self.logger.warning(f"Could not find post button: {e}")
                    # Try alternative selector
                    try:
                        await page.click('.share-box-feed-entry__trigger', timeout=5000)
                        await self._human_delay(1, 2)
                    except Exception as e2:
                        self.logger.error(f"Alternative post button also failed: {e2}")
                        return False

                # Find the text editor and type the post
                try:
                    # LinkedIn uses a contenteditable div for the post editor
                    editor = page.locator('div[contenteditable="true"][role="textbox"]').first
                    await editor.wait_for(state="visible", timeout=5000)
                    await editor.click()

                    # Clear any existing text
                    await page.keyboard.press("Control+A")
                    await page.keyboard.press("Delete")
                    await self._human_delay(0.5, 1)

                    # Type the post content
                    await self._simulate_typing(post_content, 'div[contenteditable="true"][role="textbox"]')
                    await self._human_delay(2, 3)

                except Exception as e:
                    self.logger.error(f"Could not type post: {e}")
                    return False

                # Click the Post button
                try:
                    post_button = page.locator('button:has-text("Post")').first
                    await post_button.click(timeout=5000)
                    await self._human_delay(3, 5)

                    # Wait for confirmation
                    await page.wait_for_load_state("networkidle")

                    self.logger.info("Post published successfully!")
                    self.logger.log_post(post_content, "success")

                    # Archive the post
                    if post_metadata:
                        self._archive_post(post_content, post_metadata)

                    return True

                except Exception as e:
                    self.logger.error(f"Could not click Post button: {e}")
                    # Check if post was already posted
                    if "posted" in page.url.lower():
                        self.logger.info("Post appears to have been published")
                        return True
                    return False

            except Exception as e:
                self.logger.error(f"Post attempt {attempt + 1} failed: {e}")
                if attempt < max_retries - 1:
                    retry_delay = safety_config.get("retry_delay_seconds", 60)
                    self.logger.info(f"Retrying in {retry_delay} seconds...")
                    await asyncio.sleep(retry_delay)

        self.logger.error(f"Post failed after {max_retries} attempts")
        self.logger.log_post(post_content, "failed", "Max retries exceeded")
        return False

    def _archive_post(self, post_content: str, metadata: Dict):
        """Archive a successfully posted item."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        archive_file = self.posted_dir / f"post_{timestamp}.json"

        archive_data = {
            "posted_at": datetime.now().isoformat(),
            "content": post_content,
            "metadata": metadata
        }

        with open(archive_file, "w", encoding="utf-8") as f:
            json.dump(archive_data, f, indent=2, ensure_ascii=False)

        self.logger.log_action("post_archived", {"file": str(archive_file)})

    async def close(self):
        """Cleanup resources."""
        await self.auth.logout()
