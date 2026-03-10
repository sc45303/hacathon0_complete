"""
LinkedIn Automation Runner
Master script that orchestrates all LinkedIn automation components
"""

import asyncio
import json
import sys
import argparse
from pathlib import Path
from datetime import datetime
from typing import Optional

from linkedin_logger import LinkedInLogger
from linkedin_auth import LinkedInAuth
from linkedin_content_generator import LinkedInContentGenerator
from linkedin_posting_engine import LinkedInPostingEngine
from linkedin_scheduler import LinkedInScheduler
from linkedin_file_watcher import LinkedInManualPostWatcher


class LinkedInAutomation:
    """Main LinkedIn automation orchestrator."""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.config_path = self.vault_path / "linkedin" / "config.json"
        # Credentials are inside the vault folder
        self.credentials_path = self.vault_path / "credentials" / "linkedin_credentials.json"

        self.logger = LinkedInLogger(vault_path)
        self.config = self._load_config()

        # Initialize components
        self.scheduler = LinkedInScheduler(vault_path, str(self.config_path))
        self.content_generator = LinkedInContentGenerator(vault_path, str(self.config_path))
        self.posting_engine = LinkedInPostingEngine(
            vault_path, str(self.config_path), str(self.credentials_path)
        )
        self.file_watcher = LinkedInManualPostWatcher(vault_path, str(self.config_path), self.scheduler)

        self.logger.info("LinkedIn Automation initialized")

    def _load_config(self) -> dict:
        """Load configuration."""
        if self.config_path.exists():
            with open(self.config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    async def generate_and_schedule_post(self, content_type: Optional[str] = None, topic: Optional[str] = None):
        """Generate a new post and schedule it."""
        self.logger.info("Generating new LinkedIn post...")

        # Generate post
        post = self.content_generator.generate_post(content_type=content_type, topic=topic)

        self.logger.info(f"Generated post: {post['character_count']} chars, type: {post['content_type']}")

        # Schedule post
        schedule_id = self.scheduler.schedule_post(
            post_content=post['content'],
            metadata={
                'content_type': post['content_type'],
                'topic': post['topic'],
                'generated_at': post['generated_at']
            }
        )

        self.logger.info(f"Post scheduled with ID: {schedule_id}")

        return schedule_id

    async def post_scheduled_content(self):
        """Post any due scheduled content."""
        due_posts = self.scheduler.get_due_posts()

        if not due_posts:
            self.logger.debug("No posts due for posting")
            return 0

        posted_count = 0

        for post in due_posts:
            self.logger.info(f"Posting scheduled content: {post['id']}")

            success = await self.posting_engine.post(
                post_content=post['content'],
                post_metadata=post.get('metadata', {})
            )

            if success:
                self.scheduler.mark_posted(post['id'])
                posted_count += 1
            else:
                self.scheduler.mark_failed(post['id'], "Posting failed")

        return posted_count

    async def run_once(self):
        """Run a single automation cycle."""
        self.logger.info("Starting LinkedIn automation cycle...")

        try:
            # Process existing manual post files
            manual_count = self.file_watcher.process_existing_files()
            if manual_count > 0:
                self.logger.info(f"Processed {manual_count} manual post file(s)")

            # Check if we should post now
            if self.scheduler.should_post_now():
                self.logger.info("Posting time reached!")

                # Try to post scheduled content first
                posted = await self.post_scheduled_content()

                if posted == 0:
                    # No scheduled posts, generate new one
                    if self.config.get("linkedin", {}).get("auto_generate_content", True):
                        await self.generate_and_schedule_post()
                        # Post immediately if it's a manual post or priority
                        await self.post_scheduled_content()
            else:
                next_post = self.scheduler.get_posting_time()
                self.logger.info(f"Next post scheduled for: {next_post}")

            # Get schedule summary
            summary = self.scheduler.get_schedule_summary()
            self.logger.info(f"Schedule summary: {summary['scheduled']} scheduled, {summary['posted']} posted")

        except Exception as e:
            self.logger.error(f"Automation cycle error: {e}")
            raise
        finally:
            await self.posting_engine.close()

    async def run_continuous(self, check_interval_minutes: int = 15):
        """Run automation continuously."""
        self.logger.info(f"Starting continuous LinkedIn automation (check every {check_interval_minutes} min)")

        # Start file watcher in background
        import threading
        watcher_thread = threading.Thread(
            target=self.file_watcher.start,
            kwargs={'blocking': False},
            daemon=True
        )
        watcher_thread.start()

        try:
            while True:
                await self.run_once()
                await asyncio.sleep(check_interval_minutes * 60)
        except KeyboardInterrupt:
            self.logger.info("Stopping LinkedIn automation...")
            self.file_watcher.stop()
        finally:
            await self.posting_engine.close()

    def get_status(self) -> dict:
        """Get automation status."""
        return {
            "status": "running",
            "config": self.config.get("linkedin", {}),
            "schedule": self.scheduler.get_schedule_summary(),
            "vault_path": str(self.vault_path)
        }


async def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="LinkedIn Automation")
    parser.add_argument("--vault", default=str(Path(__file__).parent.parent), help="Vault path")
    parser.add_argument("--generate", action="store_true", help="Generate and schedule a post")
    parser.add_argument("--post", action="store_true", help="Post scheduled content now")
    parser.add_argument("--run", action="store_true", help="Run single automation cycle")
    parser.add_argument("--continuous", action="store_true", help="Run continuously")
    parser.add_argument("--interval", type=int, default=15, help="Check interval in minutes")
    parser.add_argument("--status", action="store_true", help="Show status")
    parser.add_argument("--content-type", type=str, help="Content type for generation")
    parser.add_argument("--topic", type=str, help="Topic for generation")

    args = parser.parse_args()

    vault_path = Path(args.vault)
    if vault_path.name != "AI_Employee_Vault":
        vault_path = vault_path / "AI_Employee_Vault"

    automation = LinkedInAutomation(str(vault_path))

    if args.status:
        status = automation.get_status()
        print(json.dumps(status, indent=2))
        return

    if args.generate:
        await automation.generate_and_schedule_post(
            content_type=args.content_type,
            topic=args.topic
        )
        print("Post generated and scheduled!")
        return

    if args.post:
        posted = await automation.post_scheduled_content()
        print(f"Posted {posted} content(s)!")
        return

    if args.run:
        await automation.run_once()
        print("Automation cycle complete!")
        return

    if args.continuous:
        await automation.run_continuous(check_interval_minutes=args.interval)
        return

    # Default: run single cycle
    await automation.run_once()
    print("Automation cycle complete!")


if __name__ == "__main__":
    asyncio.run(main())
