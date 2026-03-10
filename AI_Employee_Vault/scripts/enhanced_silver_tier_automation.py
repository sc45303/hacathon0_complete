"""
Enhanced Silver Tier Automation
Runs all components: Email Watcher, LinkedIn Scheduler, Qwen Reasoning, Plan Executor, Approval Processor
Preserves Qwen CLI functionality
"""

import os
import sys
import time
import threading
import signal
from pathlib import Path
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))


class EnhancedSilverTierAutomation:
    """Master orchestrator for all AI Employee components."""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.running = False
        self.threads = []

        print("=" * 70)
        print("ENHANCED SILVER TIER AUTOMATION")
        print("=" * 70)
        print()
        print("Starting all AI Employee components...")
        print()

    def _run_gmail_watcher(self):
        """Run enhanced Gmail watcher."""
        try:
            from gmail_watcher_enhanced import EnhancedGmailWatcher

            watcher = EnhancedGmailWatcher(
                vault_path=str(self.vault_path),
                check_interval=120  # Check every 2 minutes
            )

            print("[Gmail Watcher] Starting...")
            watcher.run(once=False)

        except Exception as e:
            print(f"[Gmail Watcher] Error: {e}")

    def _run_linkedin_scheduler(self):
        """Run enhanced LinkedIn scheduler."""
        try:
            from linkedin_scheduler_enhanced import EnhancedLinkedInScheduler

            scheduler = EnhancedLinkedInScheduler(
                vault_path=str(self.vault_path)
            )

            print("[LinkedIn Scheduler] Starting...")
            scheduler.run_scheduler(once=False)

        except Exception as e:
            print(f"[LinkedIn Scheduler] Error: {e}")

    def _run_qwen_reasoning(self):
        """Run Qwen reasoning loop."""
        try:
            from qwen_reasoning_loop import QwenReasoningLoop

            loop = QwenReasoningLoop(vault_path=str(self.vault_path))

            print("[Qwen Reasoning] Starting (30 sec interval)...")

            while self.running:
                results = loop.run_cycle()
                print(f"[Qwen Reasoning] Processed: {results}")
                time.sleep(30)

        except Exception as e:
            print(f"[Qwen Reasoning] Error: {e}")

    def _run_plan_executor(self):
        """Run automatic plan executor."""
        try:
            from plan_executor import AutomaticPlanExecutor

            executor = AutomaticPlanExecutor(vault_path=str(self.vault_path))

            print("[Plan Executor] Starting (30 sec interval)...")

            while self.running:
                results = executor.run_cycle()
                print(f"[Plan Executor] Executed: {results['plans_executed']} plans")
                time.sleep(30)

        except Exception as e:
            print(f"[Plan Executor] Error: {e}")

    def _run_approval_processor(self):
        """Run approval workflow processor."""
        try:
            from approval_workflow import ApprovalWorkflowManager

            processor = ApprovalWorkflowManager(vault_path=str(self.vault_path))

            print("[Approval Processor] Starting (60 sec interval)...")

            while self.running:
                results = processor.run_cycle()
                print(f"[Approval Processor] Processed: {results}")
                time.sleep(60)

        except Exception as e:
            print(f"[Approval Processor] Error: {e}")

    def start(self):
        """Start all components in separate threads."""
        self.running = True

        # Start Gmail Watcher thread
        gmail_thread = threading.Thread(target=self._run_gmail_watcher, daemon=True)
        gmail_thread.start()
        self.threads.append(gmail_thread)

        # Start LinkedIn Scheduler thread
        linkedin_thread = threading.Thread(target=self._run_linkedin_scheduler, daemon=True)
        linkedin_thread.start()
        self.threads.append(linkedin_thread)

        # Start Qwen Reasoning thread
        qwen_thread = threading.Thread(target=self._run_qwen_reasoning, daemon=True)
        qwen_thread.start()
        self.threads.append(qwen_thread)

        # Start Plan Executor thread
        plan_thread = threading.Thread(target=self._run_plan_executor, daemon=True)
        plan_thread.start()
        self.threads.append(plan_thread)

        # Start Approval Processor thread
        approval_thread = threading.Thread(target=self._run_approval_processor, daemon=True)
        approval_thread.start()
        self.threads.append(approval_thread)

        print()
        print("=" * 70)
        print("ALL COMPONENTS RUNNING")
        print("=" * 70)
        print()
        print("Active Components:")
        print("  ✅ Gmail Watcher (checking every 2 min)")
        print("  ✅ LinkedIn Scheduler (checking every 1 min)")
        print("  ✅ Qwen Reasoning (processing every 30 sec)")
        print("  ✅ Plan Executor (executing every 30 sec)")
        print("  ✅ Approval Processor (processing every 60 sec)")
        print()
        print("Qwen CLI Commands Available:")
        print('  qwen "Send email to test@example.com about Meeting"')
        print('  qwen "Post on LinkedIn about AI trends"')
        print('  qwen "What\'s the status?"')
        print()
        print("Press Ctrl+C to stop all components")
        print("=" * 70)

        # Keep main thread alive
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        """Stop all components."""
        print("\nStopping all components...")
        self.running = False

        # Wait for threads to finish
        for thread in self.threads:
            thread.join(timeout=5)

        print("All components stopped.")
        print("Goodbye!")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Enhanced Silver Tier Automation')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--continuous', action='store_true',
                       help='Run continuously')

    args = parser.parse_args()

    # Handle signals
    def signal_handler(sig, frame):
        print("\nInterrupted by user")
        sys.exit(0)

    signal.signal(signal.SIGINT, signal_handler)

    # Start automation
    automation = EnhancedSilverTierAutomation(vault_path=args.vault)
    automation.start()


if __name__ == '__main__':
    main()
