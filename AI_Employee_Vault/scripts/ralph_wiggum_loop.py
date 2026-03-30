"""
Ralph Wiggum Persistence Loop - Gold Tier Feature

Keeps the AI agent working autonomously until tasks are complete.
Named after the Simpsons character who never gives up.

"The Ralph Loop" - Works until the job is done!
"""

import os
import sys
import time
import json
import logging
import subprocess
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Callable


class RalphWiggumLoop:
    """
    Autonomous task completion loop.
    
    Continuously processes tasks until completion, with:
    - Automatic retry on failure
    - Progress tracking
    - Completion detection
    - Graceful error handling
    """

    def __init__(self, vault_path: str, 
                 max_iterations: int = 10,
                 iteration_delay: int = 30,
                 completion_timeout: int = 3600):
        """
        Initialize Ralph Wiggum Loop.

        Args:
            vault_path: Path to AI Employee vault
            max_iterations: Maximum loop iterations before giving up
            iteration_delay: Seconds between iterations
            completion_timeout: Max seconds before timeout
        """
        self.vault_path = Path(vault_path)
        self.max_iterations = max_iterations
        self.iteration_delay = iteration_delay
        self.completion_timeout = completion_timeout

        # Paths
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.plans = self.vault_path / 'Plans'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.approved = self.vault_path / 'Approved'
        self.done = self.vault_path / 'Done'
        self.in_progress = self.vault_path / 'In_Progress'
        self.logs_dir = self.vault_path / 'Logs'
        self.briefings = self.vault_path / 'Briefings'

        # Ensure directories exist
        for dir_path in [self.in_progress, self.logs_dir, self.briefings]:
            dir_path.mkdir(parents=True, exist_ok=True)

        # Setup logging
        self._setup_logging()

        # State tracking
        self.current_iteration = 0
        self.start_time = None
        self.task_registry = {}

    def _setup_logging(self):
        """Setup logging."""
        log_file = self.logs_dir / 'ralph_loop.log'

        self.logger = logging.getLogger('RalphLoop')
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

    def _get_pending_tasks(self) -> List[Path]:
        """Get all pending tasks from Needs_Action and Inbox."""
        pending = []

        # Check Inbox
        if self.inbox.exists():
            pending.extend(self.inbox.glob('*.md'))

        # Check Needs_Action
        if self.needs_action.exists():
            for subdir in self.needs_action.iterdir():
                if subdir.is_dir():
                    pending.extend(subdir.glob('*.md'))
            # Also check root Needs_Action
            pending.extend(self.needs_action.glob('*.md'))

        # Remove already processed
        processed = set()
        if self.done.exists():
            for done_file in self.done.rglob('*.md'):
                processed.add(done_file.name)

        pending = [p for p in pending if p.name not in processed]

        return pending

    def _get_in_progress_tasks(self) -> List[Path]:
        """Get tasks currently in progress."""
        in_progress = []

        if self.in_progress.exists():
            for agent_dir in self.in_progress.iterdir():
                if agent_dir.is_dir():
                    in_progress.extend(agent_dir.glob('*.md'))

        return in_progress

    def _claim_task(self, task_file: Path, agent_name: str = 'ralph') -> Optional[Path]:
        """
        Claim a task by moving it to In_Progress.

        Args:
            task_file: Path to task file
            agent_name: Name of agent claiming task

        Returns:
            New path in In_Progress or None
        """
        try:
            in_progress_dir = self.in_progress / agent_name
            in_progress_dir.mkdir(parents=True, exist_ok=True)

            new_path = in_progress_dir / task_file.name
            task_file.rename(new_path)

            self.logger.info(f"Claimed task: {task_file.name} → {agent_name}/")
            return new_path

        except Exception as e:
            self.logger.error(f"Failed to claim task {task_file.name}: {e}")
            return None

    def _release_task(self, task_file: Path, destination: Path):
        """
        Release a task to destination folder.

        Args:
            task_file: Current task path
            destination: Destination folder
        """
        try:
            dest_path = destination / task_file.name
            task_file.rename(dest_path)
            self.logger.info(f"Released task: {task_file.name} → {destination.name}/")
        except Exception as e:
            self.logger.error(f"Failed to release task {task_file.name}: {e}")

    def _is_task_complete(self, task_file: Path) -> bool:
        """
        Check if a task is complete.

        Completion strategies:
        1. File moved to Done folder
        2. Task contains completion marker
        3. Associated plan is marked complete

        Args:
            task_file: Path to task file

        Returns:
            True if complete
        """
        # Check if in Done folder
        if str(task_file).startswith(str(self.done)):
            return True

        # Check content for completion markers
        if task_file.exists():
            content = task_file.read_text()
            completion_markers = [
                '<promise>TASK_COMPLETE</promise>',
                '[x] All steps completed',
                'Status: completed',
                'TASK_COMPLETE'
            ]
            for marker in completion_markers:
                if marker in content:
                    return True

        # Check associated plan
        plan_name = task_file.stem.replace('EMAIL_', 'PLAN_').replace('WHATSAPP_', 'PLAN_')
        plan_file = self.plans / f"{plan_name}.md"
        if plan_file.exists():
            content = plan_file.read_text()
            if 'All steps completed' in content or 'Status: completed' in content:
                return True

        return False

    def _has_made_progress(self) -> bool:
        """Check if any progress was made in last iteration."""
        # Check logs for recent completions
        today_log = self.logs_dir / f"{datetime.now().strftime('%Y-%m-%d')}.json"
        if today_log.exists():
            try:
                content = today_log.read_text()
                # Look for success entries in last 5 minutes
                recent_success = 'result": "success' in content or 'completed' in content
                return recent_success
            except:
                pass
        return False

    def _execute_qwen_reasoning(self) -> bool:
        """
        Execute Qwen reasoning loop.

        Returns:
            True if reasoning completed successfully
        """
        try:
            self.logger.info("Executing Qwen reasoning loop...")

            # Run qwen_reasoning_loop.py
            reasoning_script = Path(__file__).parent / 'qwen_reasoning_loop.py'
            if not reasoning_script.exists():
                self.logger.warning("qwen_reasoning_loop.py not found")
                return False

            result = subprocess.run(
                [sys.executable, str(reasoning_script), '--run-once'],
                capture_output=True,
                text=True,
                timeout=300  # 5 minute timeout
            )

            if result.returncode == 0:
                self.logger.info("Qwen reasoning completed successfully")
                return True
            else:
                self.logger.error(f"Qwen reasoning failed: {result.stderr}")
                return False

        except subprocess.TimeoutExpired:
            self.logger.error("Qwen reasoning timed out (5 min)")
            return False
        except Exception as e:
            self.logger.error(f"Error executing Qwen reasoning: {e}")
            return False

    def _execute_approval_workflow(self) -> bool:
        """
        Execute approval workflow processor.

        Returns:
            True if workflow completed successfully
        """
        try:
            self.logger.info("Executing approval workflow...")

            approval_script = Path(__file__).parent / 'approval_workflow.py'
            if not approval_script.exists():
                self.logger.warning("approval_workflow.py not found")
                return False

            result = subprocess.run(
                [sys.executable, str(approval_script), '--run-once'],
                capture_output=True,
                text=True,
                timeout=300
            )

            if result.returncode == 0:
                self.logger.info("Approval workflow completed successfully")
                return True
            else:
                self.logger.error(f"Approval workflow failed: {result.stderr}")
                return False

        except subprocess.TimeoutExpired:
            self.logger.error("Approval workflow timed out")
            return False
        except Exception as e:
            self.logger.error(f"Error executing approval workflow: {e}")
            return False

    def _execute_plan_executor(self) -> bool:
        """
        Execute plan executor.

        Returns:
            True if execution completed successfully
        """
        try:
            self.logger.info("Executing plan executor...")

            plan_executor = Path(__file__).parent / 'plan_executor.py'
            if not plan_executor.exists():
                self.logger.warning("plan_executor.py not found")
                return False

            result = subprocess.run(
                [sys.executable, str(plan_executor), '--run-once'],
                capture_output=True,
                text=True,
                timeout=300
            )

            if result.returncode == 0:
                self.logger.info("Plan execution completed successfully")
                return True
            else:
                self.logger.error(f"Plan execution failed: {result.stderr}")
                return False

        except subprocess.TimeoutExpired:
            self.logger.error("Plan execution timed out")
            return False
        except Exception as e:
            self.logger.error(f"Error executing plan executor: {e}")
            return False

    def _run_iteration(self) -> bool:
        """
        Run one iteration of the Ralph Loop.

        Returns:
            True if progress was made
        """
        self.current_iteration += 1
        self.logger.info(f"=== RALPH LOOP ITERATION {self.current_iteration}/{self.max_iterations} ===")

        # Step 1: Execute Qwen reasoning (creates plans from tasks)
        qwen_success = self._execute_qwen_reasoning()

        # Step 2: Execute plan executor (processes plans)
        plan_success = self._execute_plan_executor()

        # Step 3: Execute approval workflow (processes approvals)
        approval_success = self._execute_approval_workflow()

        # Check if any progress was made
        progress_made = qwen_success or plan_success or approval_success

        if progress_made:
            self.logger.info("✅ Progress made in this iteration")
        else:
            self.logger.warning("⚠️ No progress made in this iteration")

        return progress_made

    def _check_completion_conditions(self) -> Tuple[bool, str]:
        """
        Check if completion conditions are met.

        Returns:
            Tuple of (is_complete, reason)
        """
        # Check iteration limit
        if self.current_iteration >= self.max_iterations:
            return True, "Max iterations reached"

        # Check timeout
        if self.start_time and (datetime.now() - self.start_time).total_seconds() > self.completion_timeout:
            return True, "Timeout exceeded"

        # Check if all tasks are complete
        pending = self._get_pending_tasks()
        in_progress = self._get_in_progress_tasks()

        if not pending and not in_progress:
            return True, "All tasks completed"

        # Check if stuck (no progress for 3 iterations)
        if not self._has_made_progress() and self.current_iteration >= 3:
            return True, "No progress - appears stuck"

        return False, "Still working"

    def _generate_completion_report(self, completion_reason: str) -> Path:
        """
        Generate completion report.

        Args:
            completion_reason: Why the loop stopped

        Returns:
            Path to report file
        """
        report = f"""---
generated: {datetime.now().isoformat()}
loop_iterations: {self.current_iteration}
completion_reason: {completion_reason}
---

# Ralph Wiggum Loop - Completion Report

## Summary

- **Start Time:** {self.start_time.strftime('%Y-%m-%d %H:%M:%S') if self.start_time else 'N/A'}
- **End Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **Total Iterations:** {self.current_iteration}
- **Completion Reason:** {completion_reason}

## Task Status

### Pending Tasks
{len(self._get_pending_tasks())} tasks remaining

### In Progress Tasks
{len(self._get_in_progress_tasks())} tasks in progress

### Completed Tasks
"""

        # Count completed tasks
        completed = 0
        if self.done.exists():
            for done_file in self.done.rglob('*.md'):
                completed += 1

        report += f"{completed} tasks completed\n"

        report += f"""
## Recommendation

"""

        if completion_reason == "All tasks completed":
            report += "✅ All tasks completed successfully! No further action needed.\n"
        elif completion_reason == "Max iterations reached":
            report += "⚠️ Max iterations reached. Some tasks may need manual intervention.\n"
            report += "\n### Remaining Tasks:\n"
            for task in self._get_pending_tasks()[:5]:
                report += f"- {task.name}\n"
        elif completion_reason == "Timeout exceeded":
            report += "⏰ Loop timed out. Consider increasing timeout or checking for stuck tasks.\n"
        elif completion_reason == "No progress - appears stuck":
            report += "🔴 Loop appears stuck. Manual review recommended.\n"
            report += "\n### Stuck Tasks:\n"
            for task in self._get_pending_tasks()[:5]:
                report += f"- {task.name}\n"

        report += f"""
---
*Generated by Ralph Wiggum Loop*
"""

        report_file = self.briefings / f"Ralph_Loop_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        report_file.write_text(report, encoding='utf-8')

        return report_file

    def run(self, task_description: str = None, once: bool = False):
        """
        Run the Ralph Wiggum Persistence Loop.

        Args:
            task_description: Optional description of task to complete
            once: If True, run one iteration and exit
        """
        self.logger.info("🚀 Starting Ralph Wiggum Persistence Loop")
        if task_description:
            self.logger.info(f"Task: {task_description}")

        self.start_time = datetime.now()
        self.current_iteration = 0

        try:
            while True:
                # Run iteration
                self._run_iteration()

                # Check completion
                is_complete, reason = self._check_completion_conditions()

                if is_complete:
                    self.logger.info(f"✅ Loop complete: {reason}")
                    report = self._generate_completion_report(reason)
                    self.logger.info(f"Completion report: {report.name}")
                    break

                if once:
                    break

                # Wait before next iteration
                self.logger.info(f"Waiting {self.iteration_delay}s before next iteration...")
                time.sleep(self.iteration_delay)

        except KeyboardInterrupt:
            self.logger.info("⚠️ Loop interrupted by user")
        except Exception as e:
            self.logger.error(f"❌ Loop error: {e}")
            raise
        finally:
            self.logger.info("🏁 Ralph Wiggum Loop finished")

    def run_with_completion_promise(self, task_description: str,
                                   completion_marker: str = "TASK_COMPLETE"):
        """
        Run loop with completion promise detection.

        Args:
            task_description: Task to complete
            completion_marker: Marker to look for in output
        """
        self.logger.info(f"Running with completion promise: {completion_marker}")

        def check_completion():
            # Check logs for completion marker
            today_log = self.logs_dir / f"{datetime.now().strftime('%Y-%m-%d')}.json"
            if today_log.exists():
                content = today_log.read_text()
                return completion_marker in content
            return False

        self.start_time = datetime.now()

        while not check_completion():
            is_complete, reason = self._check_completion_conditions()
            if is_complete:
                break
            self._run_iteration()
            time.sleep(self.iteration_delay)

        self.logger.info("Completion promise detected!")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Ralph Wiggum Persistence Loop')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--task', type=str,
                       help='Task description')
    parser.add_argument('--max-iterations', type=int, default=10,
                       help='Maximum iterations (default: 10)')
    parser.add_argument('--delay', type=int, default=30,
                       help='Delay between iterations in seconds (default: 30)')
    parser.add_argument('--timeout', type=int, default=3600,
                       help='Timeout in seconds (default: 3600)')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--continuous', action='store_true',
                       help='Run continuously until completion')

    args = parser.parse_args()

    # Create loop
    loop = RalphWiggumLoop(
        vault_path=args.vault,
        max_iterations=args.max_iterations,
        iteration_delay=args.delay,
        completion_timeout=args.timeout
    )

    if args.once:
        print("Running one iteration...")
        loop.run(once=True)
    elif args.continuous:
        print("🚀 Starting Ralph Wiggum Persistence Loop (Continuous Mode)")
        print(f"Max iterations: {args.max_iterations}")
        print(f"Delay: {args.delay}s")
        print(f"Timeout: {args.timeout}s")
        print("=" * 60)
        loop.run(task_description=args.task)
    else:
        print("Running with default settings...")
        loop.run(task_description=args.task)


if __name__ == '__main__':
    main()
