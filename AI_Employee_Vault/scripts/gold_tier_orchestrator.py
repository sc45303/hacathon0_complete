"""
Gold Tier Automation - Master Orchestrator

Orchestrates all Gold Tier features:
- CEO Briefing Generator (Weekly/Monthly)
- Ralph Wiggum Persistence Loop
- Twitter/X Auto-Posting
- Facebook/Instagram Watcher
- Error Recovery & Graceful Degradation
- Comprehensive Audit Logging

Run this script to activate your Gold Tier AI Employee!
"""

import os
import sys
import time
import signal
import logging
import subprocess
import multiprocessing
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional


class GoldTierOrchestrator:
    """Master orchestrator for Gold Tier AI Employee."""

    def __init__(self, vault_path: str):
        """
        Initialize Gold Tier Orchestrator.

        Args:
            vault_path: Path to AI Employee vault
        """
        self.vault_path = Path(vault_path)
        self.scripts_dir = self.vault_path / 'scripts'
        self.logs_dir = self.vault_path / 'Logs'
        self.briefings_dir = self.vault_path / 'Briefings'

        # Ensure directories exist
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        self.briefings_dir.mkdir(parents=True, exist_ok=True)

        # Setup logging
        self._setup_logging()

        # Process management
        self.processes: Dict[str, subprocess.Popen] = {}
        self.running = False

        # Register signal handlers
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)

        # Component configuration
        self.components = {
            'gmail_watcher': {
                'script': 'gmail_watcher_enhanced.py',
                'interval': 120,  # 2 minutes
                'enabled': True
            },
            'linkedin_scheduler': {
                'script': 'linkedin_scheduler_enhanced.py',
                'interval': 60,  # 1 minute
                'enabled': True
            },
            'twitter_poster': {
                'script': 'twitter_poster.py',
                'interval': 7200,  # 2 hours
                'enabled': True
            },
            'facebook_instagram_watcher': {
                'script': 'facebook_instagram_watcher.py',
                'interval': 300,  # 5 minutes
                'enabled': True
            },
            'qwen_reasoning': {
                'script': 'qwen_reasoning_loop.py',
                'interval': 30,  # 30 seconds
                'enabled': True
            },
            'approval_workflow': {
                'script': 'approval_workflow.py',
                'interval': 60,  # 1 minute
                'enabled': True
            },
            'plan_executor': {
                'script': 'plan_executor.py',
                'interval': 30,  # 30 seconds
                'enabled': True
            },
            'ceo_briefing': {
                'script': 'ceo_briefing_generator.py',
                'interval': 604800,  # 7 days (weekly)
                'enabled': True,
                'scheduled_day': 0  # Monday (0=Monday)
            },
            'error_recovery': {
                'script': 'error_recovery.py',
                'interval': 3600,  # 1 hour
                'enabled': True
            },
            'odoo_integration': {
                'script': 'odoo_integration.py',
                'interval': 600,  # 10 minutes
                'enabled': True
            },
            'ralph_loop': {
                'script': 'ralph_wiggum_loop.py',
                'interval': 0,  # Continuous (special handling)
                'enabled': True
            }
        }

    def _setup_logging(self):
        """Setup logging."""
        log_file = self.logs_dir / 'gold_tier_orchestrator.log'

        self.logger = logging.getLogger('GoldTierOrchestrator')
        self.logger.setLevel(logging.INFO)

        if not self.logger.handlers:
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

    def _signal_handler(self, signum, frame):
        """Handle shutdown signals."""
        self.logger.info(f"Received signal {signum}, shutting down...")
        self.running = False

    def _start_component(self, component_name: str) -> bool:
        """
        Start a component process.

        Args:
            component_name: Name of component to start

        Returns:
            True if started successfully
        """
        config = self.components.get(component_name)
        if not config or not config['enabled']:
            return False

        script_path = self.scripts_dir / config['script']
        if not script_path.exists():
            self.logger.warning(f"Script not found: {script_path}")
            return False

        try:
            # Start component in continuous mode
            cmd = [sys.executable, str(script_path), '--continuous']
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                cwd=str(self.scripts_dir)
            )

            self.processes[component_name] = process
            self.logger.info(f"Started {component_name} (PID: {process.pid})")

            return True

        except Exception as e:
            self.logger.error(f"Failed to start {component_name}: {e}")
            return False

    def _stop_component(self, component_name: str):
        """
        Stop a component process.

        Args:
            component_name: Name of component to stop
        """
        if component_name not in self.processes:
            return

        process = self.processes[component_name]
        try:
            process.terminate()
            process.wait(timeout=5)
            self.logger.info(f"Stopped {component_name}")
        except Exception as e:
            self.logger.error(f"Error stopping {component_name}: {e}")
            process.kill()

        del self.processes[component_name]

    def _check_component_health(self, component_name: str) -> bool:
        """
        Check if component is healthy.

        Args:
            component_name: Name of component

        Returns:
            True if healthy
        """
        if component_name not in self.processes:
            return False

        process = self.processes[component_name]
        return process.poll() is None  # None = still running

    def _restart_component(self, component_name: str):
        """
        Restart a component.

        Args:
            component_name: Name of component
        """
        self.logger.info(f"Restarting {component_name}...")
        self._stop_component(component_name)
        time.sleep(2)
        self._start_component(component_name)

    def _generate_ceo_briefing_if_scheduled(self):
        """Generate CEO briefing if it's the scheduled day."""
        config = self.components['ceo_briefing']
        if not config['enabled']:
            return

        today = datetime.now().weekday()
        scheduled_day = config.get('scheduled_day', 0)  # Monday

        if today == scheduled_day:
            self.logger.info("Generating weekly CEO briefing (scheduled day)")
            script_path = self.scripts_dir / config['script']
            if script_path.exists():
                try:
                    subprocess.run(
                        [sys.executable, str(script_path), '--monday'],
                        timeout=300,
                        capture_output=True
                    )
                    self.logger.info("CEO briefing generated successfully")
                except Exception as e:
                    self.logger.error(f"Error generating CEO briefing: {e}")

    def _process_error_recovery_queue(self):
        """Process error recovery queue."""
        config = self.components['error_recovery']
        if not config['enabled']:
            return

        script_path = self.scripts_dir / config['script']
        if script_path.exists():
            try:
                subprocess.run(
                    [sys.executable, str(script_path), '--process-queue'],
                    timeout=60,
                    capture_output=True
                )
            except Exception as e:
                self.logger.error(f"Error processing recovery queue: {e}")

    def start_all_components(self):
        """Start all enabled components."""
        self.logger.info("Starting all Gold Tier components...")

        for component_name in self.components:
            self._start_component(component_name)
            time.sleep(1)  # Stagger starts

        self.logger.info(f"Started {len(self.processes)} components")

    def stop_all_components(self):
        """Stop all components."""
        self.logger.info("Stopping all components...")

        for component_name in list(self.processes.keys()):
            self._stop_component(component_name)

        self.logger.info("All components stopped")

    def run(self, duration_hours: int = None):
        """
        Run the Gold Tier orchestrator.

        Args:
            duration_hours: Optional duration to run (hours)
        """
        self.logger.info("STARTING Gold Tier AI Employee Orchestrator")
        self.running = True

        start_time = datetime.now()

        # Start all components
        self.start_all_components()

        last_briefing_check = datetime.now()
        last_recovery_check = datetime.now()

        try:
            while self.running:
                # Check component health
                for component_name in list(self.processes.keys()):
                    if not self._check_component_health(component_name):
                        self.logger.warning(f"{component_name} is not healthy, restarting...")
                        self._restart_component(component_name)

                # Check if it's time for CEO briefing (once per day check)
                if (datetime.now() - last_briefing_check).total_seconds() > 3600:
                    self._generate_ceo_briefing_if_scheduled()
                    last_briefing_check = datetime.now()

                # Process error recovery queue (hourly)
                if (datetime.now() - last_recovery_check).total_seconds() > 3600:
                    self._process_error_recovery_queue()
                    last_recovery_check = datetime.now()

                # Check duration limit
                if duration_hours:
                    elapsed = (datetime.now() - start_time).total_seconds() / 3600
                    if elapsed >= duration_hours:
                        self.logger.info(f"Duration limit reached ({duration_hours} hours)")
                        break

                # Sleep
                time.sleep(60)

        except KeyboardInterrupt:
            self.logger.info("Interrupted by user")
        except Exception as e:
            self.logger.error(f"Orchestrator error: {e}")
        finally:
            self.running = False
            self.stop_all_components()
            self.logger.info("🏁 Gold Tier Orchestrator stopped")

    def status(self) -> Dict:
        """
        Get orchestrator status.

        Returns:
            Status dictionary
        """
        status = {
            'running': self.running,
            'components': {},
            'timestamp': datetime.now().isoformat()
        }

        for component_name, config in self.components.items():
            is_running = component_name in self.processes and self._check_component_health(component_name)
            status['components'][component_name] = {
                'enabled': config['enabled'],
                'running': is_running,
                'interval': config['interval']
            }

        return status


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Gold Tier AI Employee Orchestrator')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--duration', type=int, metavar='HOURS',
                       help='Run for N hours')
    parser.add_argument('--status', action='store_true',
                       help='Show component status')
    parser.add_argument('--start', action='store_true',
                       help='Start all components')
    parser.add_argument('--stop', action='store_true',
                       help='Stop all components')

    args = parser.parse_args()

    # Create orchestrator
    orchestrator = GoldTierOrchestrator(vault_path=args.vault)

    if args.status:
        status = orchestrator.status()
        print("\nGold Tier AI Employee Status")
        print("=" * 60)
        print(f"Running: {status['running']}")
        print(f"Timestamp: {status['timestamp']}")
        print("\nComponents:")
        for name, info in status['components'].items():
            status_icon = '🟢' if info['running'] else '⚪' if info['enabled'] else '🔴'
            print(f"  {status_icon} {name}: {'Running' if info['running'] else 'Stopped'} (interval: {info['interval']}s)")
        print("=" * 60)

    elif args.start:
        print("Starting Gold Tier AI Employee...")
        orchestrator.run(duration_hours=args.duration)

    elif args.stop:
        print("Stopping Gold Tier AI Employee...")
        orchestrator.stop_all_components()

    else:
        # Default: run continuously
        print("🚀 Gold Tier AI Employee Orchestrator")
        print("=" * 60)
        print("Starting all components:")
        for name, config in orchestrator.components.items():
            if config['enabled']:
                print(f"  ✓ {name} (interval: {config['interval']}s)")
        print("=" * 60)
        print("\nPress Ctrl+C to stop\n")
        orchestrator.run(duration_hours=args.duration)


if __name__ == '__main__':
    main()
