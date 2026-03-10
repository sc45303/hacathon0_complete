"""
LinkedIn Task Scheduler
Handles scheduled posting with cron-like functionality
"""

import json
import asyncio
from pathlib import Path
from datetime import datetime, timedelta
from typing import Optional, Dict, List
import subprocess
import sys


class LinkedInScheduler:
    """Schedule and manage LinkedIn posts."""

    def __init__(self, vault_path: str, config_path: str):
        self.vault_path = Path(vault_path)
        self.config_path = Path(config_path)
        self.config = self._load_config()

        self.scheduled_dir = self.vault_path / "linkedin" / "scheduled"
        self.scheduled_dir.mkdir(parents=True, exist_ok=True)

        self.schedule_file = self.scheduled_dir / "schedule.json"
        self.last_post_file = self.scheduled_dir / "last_post.json"

    def _load_config(self) -> Dict:
        """Load configuration."""
        if self.config_path.exists():
            with open(self.config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def _load_schedule(self) -> List[Dict]:
        """Load scheduled posts."""
        if self.schedule_file.exists():
            with open(self.schedule_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def _save_schedule(self, schedule: List[Dict]):
        """Save scheduled posts."""
        with open(self.schedule_file, "w", encoding="utf-8") as f:
            json.dump(schedule, f, indent=2)

    def _get_last_post_time(self) -> Optional[datetime]:
        """Get the time of the last post."""
        if self.last_post_file.exists():
            with open(self.last_post_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                return datetime.fromisoformat(data.get("posted_at", ""))
        return None

    def _save_last_post_time(self, post_time: datetime):
        """Save the time of the last post."""
        with open(self.last_post_file, "w", encoding="utf-8") as f:
            json.dump({"posted_at": post_time.isoformat()}, f)

    def get_posting_time(self) -> datetime:
        """Get the next scheduled posting time."""
        linkedin_config = self.config.get("linkedin", {})
        time_str = linkedin_config.get("posting_time", "09:00")
        timezone = linkedin_config.get("timezone", "UTC")

        # Parse posting time
        hour, minute = map(int, time_str.split(":"))

        # Get next occurrence
        now = datetime.now()
        next_post = now.replace(hour=hour, minute=minute, second=0, microsecond=0)

        # If already passed today, schedule for tomorrow
        if next_post <= now:
            next_post += timedelta(days=1)

        return next_post

    def should_post_now(self) -> bool:
        """Check if it's time to post."""
        linkedin_config = self.config.get("linkedin", {})

        if not linkedin_config.get("auto_posting_enabled", True):
            return False

        # Check posts per week limit
        posts_per_week = linkedin_config.get("posts_per_week", 5)
        last_post = self._get_last_post_time()

        if last_post:
            # Calculate posts in last 7 days
            week_ago = datetime.now() - timedelta(days=7)
            if last_post > week_ago:
                # Check if we've hit the weekly limit
                schedule = self._load_schedule()
                recent_posts = [
                    p for p in schedule
                    if p.get("status") == "posted"
                    and datetime.fromisoformat(p.get("posted_at", "")) > week_ago
                ]

                if len(recent_posts) >= posts_per_week:
                    return False

        # Check if it's posting time
        next_post = self.get_posting_time()
        now = datetime.now()

        # Allow posting within a 5-minute window
        time_diff = abs((next_post - now).total_seconds())
        return time_diff <= 300  # 5 minutes

    def schedule_post(self, post_content: str, metadata: Dict, scheduled_time: Optional[datetime] = None) -> str:
        """
        Schedule a post for later.

        Args:
            post_content: The post content
            metadata: Post metadata
            scheduled_time: When to post (default: next scheduled time)

        Returns:
            Schedule ID
        """
        if not scheduled_time:
            scheduled_time = self.get_posting_time()

        schedule_id = f"post_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        schedule_entry = {
            "id": schedule_id,
            "content": post_content,
            "metadata": metadata,
            "scheduled_for": scheduled_time.isoformat(),
            "status": "scheduled",
            "created_at": datetime.now().isoformat()
        }

        schedule = self._load_schedule()
        schedule.append(schedule_entry)
        self._save_schedule(schedule)

        return schedule_id

    def get_due_posts(self) -> List[Dict]:
        """Get posts that are due to be posted."""
        schedule = self._load_schedule()
        now = datetime.now()

        due_posts = []
        for post in schedule:
            if post.get("status") == "scheduled":
                scheduled_time = datetime.fromisoformat(post.get("scheduled_for", ""))
                if scheduled_time <= now:
                    due_posts.append(post)

        return due_posts

    def mark_posted(self, schedule_id: str):
        """Mark a post as posted."""
        schedule = self._load_schedule()

        for post in schedule:
            if post.get("id") == schedule_id:
                post["status"] = "posted"
                post["posted_at"] = datetime.now().isoformat()
                break

        self._save_schedule(schedule)
        self._save_last_post_time(datetime.now())

    def mark_failed(self, schedule_id: str, error: str):
        """Mark a post as failed."""
        schedule = self._load_schedule()

        for post in schedule:
            if post.get("id") == schedule_id:
                post["status"] = "failed"
                post["error"] = error
                post["failed_at"] = datetime.now().isoformat()
                break

        self._save_schedule(schedule)

    def get_schedule_summary(self) -> Dict:
        """Get summary of scheduled posts."""
        schedule = self._load_schedule()

        summary = {
            "total": len(schedule),
            "scheduled": sum(1 for p in schedule if p.get("status") == "scheduled"),
            "posted": sum(1 for p in schedule if p.get("status") == "posted"),
            "failed": sum(1 for p in schedule if p.get("status") == "failed"),
            "next_post": self.get_posting_time().isoformat(),
            "should_post_now": self.should_post_now()
        }

        return summary
