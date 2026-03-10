"""
LinkedIn Automation Logger
Centralized logging system for LinkedIn automation
"""

import logging
import json
from pathlib import Path
from datetime import datetime
from typing import Optional


class LinkedInLogger:
    """Logger for LinkedIn automation with file and console output."""

    def __init__(self, vault_path: str, log_level: str = "INFO"):
        self.vault_path = Path(vault_path)
        self.logs_dir = self.vault_path / "logs" / "linkedin"
        self.logs_dir.mkdir(parents=True, exist_ok=True)

        # Create logger
        self.logger = logging.getLogger("LinkedInAutomation")
        self.logger.setLevel(getattr(logging, log_level.upper()))

        # File handler
        log_file = self.logs_dir / f"linkedin_{datetime.now().strftime('%Y-%m-%d')}.log"
        fh = logging.FileHandler(log_file, encoding="utf-8")
        fh.setLevel(logging.DEBUG)

        # Console handler
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)

        # Formatters
        file_formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        console_formatter = logging.Formatter(
            "%(levelname)s - %(message)s"
        )

        fh.setFormatter(file_formatter)
        ch.setFormatter(console_formatter)

        # Avoid duplicate handlers
        if not self.logger.handlers:
            self.logger.addHandler(fh)
            self.logger.addHandler(ch)

    def info(self, message: str):
        self.logger.info(message)

    def debug(self, message: str):
        self.logger.debug(message)

    def warning(self, message: str):
        self.logger.warning(message)

    def error(self, message: str):
        self.logger.error(message)

    def critical(self, message: str):
        self.logger.critical(message)

    def log_post(self, post_content: str, status: str, error: Optional[str] = None):
        """Log a post attempt with details."""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "post_content": post_content[:200] + "..." if len(post_content) > 200 else post_content,
            "status": status,
            "error": error
        }

        log_file = self.logs_dir / "posts.jsonl"
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry) + "\n")

        if status == "success":
            self.info(f"Post successful: {post_content[:50]}...")
        else:
            self.error(f"Post failed: {error}")

    def log_action(self, action: str, details: dict):
        """Log an action with details."""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "details": details
        }

        log_file = self.logs_dir / "actions.jsonl"
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry) + "\n")

        self.debug(f"Action: {action} - {details}")
