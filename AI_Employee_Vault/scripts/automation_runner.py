"""
Complete Automation Runner - AI Employee
Runs ALL components automatically in background:
- Gmail Watcher (every 2 min)
- Auto Executor (every 5 min)
- Approval Processor (every 1 min)

NO manual commands needed - fully automated!
"""

import os
import sys
import time
import logging
import subprocess
import threading
from pathlib import Path
from datetime import datetime

# Add scripts to path
scripts_path = Path(__file__).parent
sys.path.insert(0, str(scripts_path))


class AutomationRunner:
    """Runs all AI Employee components automatically."""

    def __init__(self, vault_path: str):
        """
        Initialize Automation Runner.

        Args:
            vault_path: Path to AI Employee vault
        """
        self.vault_path = Path(vault_path)
        self.scripts_path = self.vault_path / 'scripts'
        self.logs_path = self.scripts_path / 'logs'

        # Ensure logs folder exists
        self.logs_path.mkdir(parents=True, exist_ok=True)

        # Setup logging
        self._setup_logging()

        # Component intervals (seconds)
        self.gmail_interval = 120  # 2 minutes
        self.executor_interval = 300  # 5 minutes
        self.approval_interval = 60  # 1 minute

        # Thread control
        self.running = True

        # Component last run times
        self.last_gmail_run = 0
        self.last_executor_run = 0
        self.last_approval_run = 0

    def _setup_logging(self):
        """Setup logging to file and console."""
        log_file = self.logs_path / 'automation_runner.log'

        # Create logger
        self.logger = logging.getLogger('AutomationRunner')
        self.logger.setLevel(logging.INFO)

        # Clear existing handlers
        self.logger.handlers = []

        # File handler
        fh = logging.FileHandler(log_file)
        fh.setLevel(logging.INFO)

        # Console handler
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)

        # Formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)

        self.logger.addHandler(fh)
        self.logger.addHandler(ch)

    def run_gmail_watcher(self):
        """Run Gmail Watcher."""
        try:
            script_path = self.scripts_path / 'gmail_watcher.py'
            if not script_path.exists():
                self.logger.error(f"Gmail Watcher not found: {script_path}")
                return

            self.logger.info("Running Gmail Watcher...")
            result = subprocess.run(
                [sys.executable, str(script_path), '--once', '--interval', '120'],
                capture_output=True,
                text=True,
                cwd=str(self.scripts_path),
                timeout=60
            )

            # Show output for debugging
            for line in result.stdout.split('\n'):
                if line.strip():
                    self.logger.info(f"  [Gmail] {line.strip()}")
            
            if result.returncode == 0:
                self.logger.info("Gmail Watcher completed")
            else:
                self.logger.error(f"Gmail Watcher failed: {result.stderr}")

        except Exception as e:
            self.logger.error(f"Error running Gmail Watcher: {e}")

    def run_auto_executor(self):
        """Run Auto Executor."""
        try:
            script_path = self.scripts_path / 'auto_executor.py'
            if not script_path.exists():
                self.logger.error(f"Auto Executor not found: {script_path}")
                return

            self.logger.info("Running Auto Executor...")
            result = subprocess.run(
                [sys.executable, str(script_path), '--once'],
                capture_output=True,
                text=True,
                cwd=str(self.scripts_path),
                timeout=600  # 10 minute timeout
            )

            if result.returncode == 0:
                self.logger.info("Auto Executor completed")
            else:
                self.logger.error(f"Auto Executor failed: {result.stderr}")

        except Exception as e:
            self.logger.error(f"Error running Auto Executor: {e}")

    def run_approval_processor(self):
        """Run Approval Processor."""
        try:
            script_path = self.scripts_path / 'approval_processor.py'
            if not script_path.exists():
                self.logger.error(f"Approval Processor not found: {script_path}")
                return

            self.logger.info("Running Approval Processor...")
            result = subprocess.run(
                [sys.executable, str(script_path), '--once'],
                capture_output=True,
                text=True,
                cwd=str(self.scripts_path),
                timeout=120
            )

            if result.returncode == 0:
                self.logger.info("Approval Processor completed")
            else:
                self.logger.error(f"Approval Processor failed: {result.stderr}")

        except Exception as e:
            self.logger.error(f"Error running Approval Processor: {e}")

    def gmail_watcher_thread(self):
        """Thread for Gmail Watcher (runs every 2 minutes)."""
        while self.running:
            current_time = time.time()
            if current_time - self.last_gmail_run >= self.gmail_interval:
                self.run_gmail_watcher()
                self.last_gmail_run = current_time
            time.sleep(10)  # Check every 10 seconds

    def auto_executor_thread(self):
        """Thread for Auto Executor (runs every 5 minutes)."""
        while self.running:
            current_time = time.time()
            if current_time - self.last_executor_run >= self.executor_interval:
                self.run_auto_executor()
                self.last_executor_run = current_time
            time.sleep(10)

    def approval_processor_thread(self):
        """Thread for Approval Processor (runs every 1 minute)."""
        while self.running:
            current_time = time.time()
            if current_time - self.last_approval_run >= self.approval_interval:
                self.run_approval_processor()
                self.last_approval_run = current_time
            time.sleep(10)

    def start(self):
        """Start all automation threads."""
        self.logger.info("=" * 60)
        self.logger.info("AI Employee - Complete Automation Starting")
        self.logger.info("=" * 60)
        self.logger.info(f"Vault: {self.vault_path}")
        self.logger.info("Components:")
        self.logger.info(f"  - Gmail Watcher: Every {self.gmail_interval}s")
        self.logger.info(f"  - Auto Executor: Every {self.executor_interval}s")
        self.logger.info(f"  - Approval Processor: Every {self.approval_interval}s")
        self.logger.info("=" * 60)

        # Create threads
        threads = [
            threading.Thread(target=self.gmail_watcher_thread, name="GmailWatcher", daemon=True),
            threading.Thread(target=self.auto_executor_thread, name="AutoExecutor", daemon=True),
            threading.Thread(target=self.approval_processor_thread, name="ApprovalProcessor", daemon=True)
        ]

        # Start threads
        for thread in threads:
            thread.start()
            self.logger.info(f"Started {thread.name}")

        self.logger.info("=" * 60)
        self.logger.info("All components running! Press Ctrl+C to stop")
        self.logger.info("=" * 60)

        # Keep main thread alive
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.logger.info("\nStopping automation...")
            self.running = False
            time.sleep(2)
            self.logger.info("Automation stopped")

    def run_once(self):
        """Run all components once (for testing)."""
        self.logger.info("Running all components once...")
        self.run_gmail_watcher()
        self.run_auto_executor()
        self.run_approval_processor()
        self.logger.info("All components completed")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='AI Employee Automation Runner')
    parser.add_argument(
        '--vault',
        default=str(Path(__file__).parent.parent),
        help='Path to vault folder'
    )
    parser.add_argument(
        '--once',
        action='store_true',
        help='Run all components once (for testing)'
    )
    parser.add_argument(
        '--install-scheduler',
        action='store_true',
        help='Install Windows Task Scheduler task'
    )
    parser.add_argument(
        '--uninstall-scheduler',
        action='store_true',
        help='Uninstall Windows Task Scheduler task'
    )

    args = parser.parse_args()

    # Create runner
    runner = AutomationRunner(vault_path=args.vault)

    if args.install_scheduler:
        # Install Windows Task Scheduler
        from task_scheduler import install_scheduler
        install_scheduler(runner.vault_path)
        return

    if args.uninstall_scheduler:
        # Uninstall Windows Task Scheduler
        from task_scheduler import uninstall_scheduler
        uninstall_scheduler()
        return

    if args.once:
        # Run once for testing
        runner.run_once()
    else:
        # Run continuously
        runner.start()


if __name__ == '__main__':
    main()
