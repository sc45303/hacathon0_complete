"""
LinkedIn Manual Post File Watcher
Watches for manual post files and schedules them automatically
"""

import json
import time
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, List
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileCreatedEvent

from linkedin_logger import LinkedInLogger


class ManualPostHandler(FileSystemEventHandler):
    """Handle new manual post files."""

    def __init__(self, vault_path: str, config_path: str, scheduler):
        self.vault_path = Path(vault_path)
        self.config_path = Path(config_path)
        self.scheduler = scheduler
        self.logger = LinkedInLogger(vault_path)

        self.manual_posts_dir = self.vault_path / "linkedin" / "manual_posts"
        self.posted_archive = self.vault_path / "linkedin" / "posted_archive"

        self.manual_posts_dir.mkdir(parents=True, exist_ok=True)
        self.posted_archive.mkdir(parents=True, exist_ok=True)

    def on_created(self, event):
        """Handle new file creation."""
        if event.is_directory:
            return

        file_path = Path(event.src_path)

        # Only process text files
        if file_path.suffix.lower() not in ['.txt', '.md', '.json']:
            return

        # Ignore hidden files
        if file_path.name.startswith('.'):
            return

        self.logger.info(f"New manual post file detected: {file_path.name}")

        # Process the file
        try:
            self._process_manual_post(file_path)
        except Exception as e:
            self.logger.error(f"Error processing manual post: {e}")

    def _process_manual_post(self, file_path: Path):
        """Process a manual post file."""
        # Wait a moment for file to be fully written
        time.sleep(1)

        # Read file content
        content = file_path.read_text(encoding='utf-8')

        # Parse based on file type
        if file_path.suffix.lower() == '.json':
            post_data = json.loads(content)
            post_content = post_data.get('content', content)
            metadata = post_data.get('metadata', {})
        else:
            post_content = content.strip()
            metadata = {
                "source": "manual",
                "filename": file_path.name
            }

        # Validate content
        if len(post_content) < 10:
            self.logger.warning(f"Post content too short: {file_path.name}")
            return

        if len(post_content) > 3000:
            self.logger.warning(f"Post content too long (>3000 chars): {file_path.name}")
            return

        # Schedule the post
        config = self._load_config()
        manual_priority = config.get("linkedin", {}).get("manual_post_priority", True)

        if manual_priority:
            # Schedule for next available slot (soon)
            from datetime import timedelta
            scheduled_time = datetime.now() + timedelta(minutes=5)
            self.logger.info(f"Scheduling manual post with priority: {file_path.name}")
        else:
            # Schedule for next regular posting time
            scheduled_time = self.scheduler.get_posting_time()
            self.logger.info(f"Scheduling manual post for next slot: {file_path.name}")

        schedule_id = self.scheduler.schedule_post(
            post_content=post_content,
            metadata=metadata,
            scheduled_time=scheduled_time
        )

        self.logger.info(f"Manual post scheduled with ID: {schedule_id}")

        # Move file to pending
        pending_dir = self.vault_path / "linkedin" / "scheduled" / "manual"
        pending_dir.mkdir(parents=True, exist_ok=True)
        
        # Add schedule ID to filename
        new_filename = f"{schedule_id}_{file_path.name}"
        new_path = pending_dir / new_filename
        file_path.rename(new_path)

        self.logger.info(f"Moved to pending: {new_filename}")

    def _load_config(self) -> Dict:
        """Load configuration."""
        if self.config_path.exists():
            with open(self.config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}


class LinkedInManualPostWatcher:
    """Watch for manual post files."""

    def __init__(self, vault_path: str, config_path: str, scheduler):
        self.vault_path = Path(vault_path)
        self.config_path = Path(config_path)
        self.scheduler = scheduler
        self.logger = LinkedInLogger(vault_path)

        self.manual_posts_dir = self.vault_path / "linkedin" / "manual_posts"
        self.manual_posts_dir.mkdir(parents=True, exist_ok=True)

        self.observer = None

    def start(self, blocking: bool = True):
        """Start watching for manual posts."""
        event_handler = ManualPostHandler(
            vault_path=str(self.vault_path),
            config_path=str(self.config_path),
            scheduler=self.scheduler
        )

        self.observer = Observer()
        self.observer.schedule(event_handler, str(self.manual_posts_dir), recursive=False)
        self.observer.start()

        self.logger.info(f"Watching for manual posts in: {self.manual_posts_dir}")

        if blocking:
            try:
                while True:
                    time.sleep(60)
            except KeyboardInterrupt:
                self.stop()

    def stop(self):
        """Stop watching."""
        if self.observer:
            self.observer.stop()
            self.observer.join()
            self.logger.info("Manual post watcher stopped")

    def process_existing_files(self) -> int:
        """Process any existing files in the manual posts folder."""
        processed = 0

        if not self.manual_posts_dir.exists():
            return 0

        event_handler = ManualPostHandler(
            vault_path=str(self.vault_path),
            config_path=str(self.config_path),
            scheduler=self.scheduler
        )

        for file_path in self.manual_posts_dir.glob("*"):
            if file_path.is_file() and file_path.suffix.lower() in ['.txt', '.md', '.json']:
                if not file_path.name.startswith('.'):
                    try:
                        event_handler._process_manual_post(file_path)
                        processed += 1
                    except Exception as e:
                        self.logger.error(f"Error processing {file_path.name}: {e}")

        return processed
