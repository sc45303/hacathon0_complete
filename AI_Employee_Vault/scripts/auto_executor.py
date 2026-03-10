"""
Auto Executor - Automatic Qwen Code Execution
Runs every 5 minutes via Task Scheduler
Automatically executes tasks in Needs_Action/ folder
Implements Ralph Wiggum loop for multi-step tasks
"""

import os
import sys
import subprocess
import time
import logging
import json
import shutil
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional, Tuple


class AutoExecutor:
    """Automatically executes tasks using Qwen Code."""
    
    # Ralph Wiggum loop settings
    MAX_ITERATIONS = 10  # Maximum retry attempts
    COMPLETION_PHRASES = [
        'TASK_COMPLETE',
        '<promise>TASK_COMPLETE</promise>',
        'task complete',
        'all tasks completed',
        'done'
    ]
    
    def __init__(self, vault_path: str, dry_run: bool = False):
        """
        Initialize Auto Executor.
        
        Args:
            vault_path: Path to AI Employee vault
            dry_run: Don't execute, just log (default: False)
        """
        self.vault_path = Path(vault_path)
        self.dry_run = dry_run
        
        # Paths
        self.needs_action = self.vault_path / 'Needs_Action'
        self.plans = self.vault_path / 'Plans'
        self.done = self.vault_path / 'Done'
        self.logs_dir = self.vault_path / 'Logs'
        self.cache_dir = self.vault_path / 'cache'
        
        # Ensure directories exist
        for dir_path in [self.needs_action, self.plans, self.done, self.logs_dir, self.cache_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self._setup_logging()
        
        # Execution tracking
        self.executed_tasks = set()
        self._load_executed_cache()
    
    def _setup_logging(self):
        """Setup logging to file and console."""
        log_file = self.logs_dir / 'auto_executor.log'

        # Create logger
        self.logger = logging.getLogger('AutoExecutor')
        self.logger.setLevel(logging.INFO)

        # File handler (UTF-8 encoding)
        fh = logging.FileHandler(log_file, encoding='utf-8')
        fh.setLevel(logging.INFO)

        # Console handler (UTF-8 encoding for Windows)
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        ch.stream = open(sys.stdout.fileno(), 'w', encoding='utf-8', closefd=False)

        # Formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)

        # Avoid duplicate handlers
        if not self.logger.handlers:
            self.logger.addHandler(fh)
            self.logger.addHandler(ch)
    
    def _load_executed_cache(self):
        """Load previously executed task IDs."""
        cache_file = self.cache_dir / 'executed_tasks.json'
        if cache_file.exists():
            try:
                self.executed_tasks = set(json.loads(cache_file.read_text()))
                self.logger.info(f"Loaded {len(self.executed_tasks)} executed task IDs")
            except Exception as e:
                self.logger.warning(f"Could not load cache: {e}")
                self.executed_tasks = set()
    
    def _save_executed_cache(self):
        """Save executed task IDs to cache."""
        cache_file = self.cache_dir / 'executed_tasks.json'
        # Keep only last 500 tasks
        tasks_list = list(self.executed_tasks)[-500:]
        cache_file.write_text(json.dumps(tasks_list, indent=2))
    
    def check_needs_action(self) -> List[Path]:
        """
        Check for files needing execution.
        
        Returns:
            List of files to process
        """
        files_to_process = []
        
        if not self.needs_action.exists():
            self.logger.warning(f"Needs_Action folder not found: {self.needs_action}")
            return files_to_process
        
        # Check main Needs_Action folder
        for file in self.needs_action.glob('*.md'):
            if file.name not in self.executed_tasks:
                # Skip metadata files (FILE_*.md.md)
                if file.name.endswith('.md.md'):
                    continue
                files_to_process.append(file)
        
        # Check subfolders (email/, whatsapp/, files/)
        for subdir in self.needs_action.iterdir():
            if subdir.is_dir():
                for file in subdir.glob('*.md'):
                    if file.name not in self.executed_tasks:
                        files_to_process.append(file)
        
        if files_to_process:
            self.logger.info(f"Found {len(files_to_process)} files to process")
        else:
            self.logger.info("No new files to process")
        
        return files_to_process
    
    def run_orchestrator(self) -> bool:
        """
        Run orchestrator to create current_task.md.
        
        Returns:
            True if successful
        """
        try:
            orchestrator_path = self.vault_path / 'scripts' / 'orchestrator.py'
            
            if not orchestrator_path.exists():
                self.logger.error(f"Orchestrator not found: {orchestrator_path}")
                return False
            
            self.logger.info("Running orchestrator...")
            
            if self.dry_run:
                self.logger.info("[DRY RUN] Would run orchestrator.py")
                return True
            
            # Run orchestrator
            result = subprocess.run(
                [sys.executable, str(orchestrator_path)],
                capture_output=True,
                text=True,
                cwd=str(self.vault_path / 'scripts'),
                timeout=60
            )
            
            if result.returncode == 0:
                self.logger.info("Orchestrator completed successfully")
                return True
            else:
                self.logger.error(f"Orchestrator failed: {result.stderr}")
                return False
                
        except subprocess.TimeoutExpired:
            self.logger.error("Orchestrator timed out")
            return False
        except Exception as e:
            self.logger.error(f"Error running orchestrator: {e}")
            return False
    
    def run_plan_generator(self) -> bool:
        """
        Run plan generator to create plans for complex tasks.

        Returns:
            True if successful
        """
        try:
            plan_gen_path = self.vault_path / 'scripts' / 'plan_generator.py'

            if not plan_gen_path.exists():
                self.logger.error(f"Plan generator not found: {plan_gen_path}")
                return False

            self.logger.info("Running plan generator...")

            if self.dry_run:
                self.logger.info("[DRY RUN] Would run plan_generator.py")
                return True

            # Run plan generator
            result = subprocess.run(
                [sys.executable, str(plan_gen_path), '--once'],
                capture_output=True,
                text=True,
                cwd=str(self.vault_path / 'scripts'),
                timeout=60
            )

            if result.returncode == 0:
                self.logger.info("Plan generator completed successfully")
                return True
            else:
                self.logger.error(f"Plan generator failed: {result.stderr}")
                return False

        except subprocess.TimeoutExpired:
            self.logger.error("Plan generator timed out")
            return False
        except Exception as e:
            self.logger.error(f"Error running plan generator: {e}")
            return False

    def run_approval_creator(self) -> bool:
        """
        Run approval creator to create approval requests from plans.

        Returns:
            True if successful
        """
        try:
            approval_creator_path = self.vault_path / 'scripts' / 'approval_creator.py'

            if not approval_creator_path.exists():
                self.logger.error(f"Approval creator not found: {approval_creator_path}")
                return False

            self.logger.info("Running approval creator...")

            if self.dry_run:
                self.logger.info("[DRY RUN] Would run approval_creator.py")
                return True

            # Run approval creator
            result = subprocess.run(
                [sys.executable, str(approval_creator_path), '--once'],
                capture_output=True,
                text=True,
                cwd=str(self.vault_path / 'scripts'),
                timeout=60
            )

            if result.returncode == 0:
                self.logger.info("Approval creator completed successfully")
                return True
            else:
                self.logger.error(f"Approval creator failed: {result.stderr}")
                return False

        except subprocess.TimeoutExpired:
            self.logger.error("Approval creator timed out")
            return False
        except Exception as e:
            self.logger.error(f"Error running approval creator: {e}")
            return False
    
    def check_current_task(self) -> Optional[str]:
        """
        Check if current_task.md exists and get task description.
        
        Returns:
            Task description or None
        """
        current_task_file = self.vault_path / 'current_task.md'
        
        if not current_task_file.exists():
            return None
        
        try:
            content = current_task_file.read_text(encoding='utf-8')
            return content.strip()
        except Exception as e:
            self.logger.error(f"Error reading current_task.md: {e}")
            return None
    
    def execute_with_qwen(self, task_description: str, iteration: int = 1) -> Tuple[bool, str]:
        """
        Execute task using Qwen Code.
        
        Args:
            task_description: Task to execute
            iteration: Current iteration number (for Ralph loop)
            
        Returns:
            (success, output) tuple
        """
        try:
            self.logger.info(f"Executing with Qwen Code (iteration {iteration}/{self.MAX_ITERATIONS})")
            
            if self.dry_run:
                self.logger.info(f"[DRY RUN] Would execute: {task_description[:100]}...")
                return True, "DRY RUN - Success"
            
            # Find Qwen Code executable
            qwen_path = self._find_qwen_executable()
            
            if not qwen_path:
                self.logger.error("Qwen Code not found. Install with: npm install -g @anthropic-ai/qwen-code")
                return False, "Qwen Code not found"
            
            self.logger.info(f"Using Qwen Code at: {qwen_path}")
            
            # Build Qwen Code command
            # Using -y flag for auto-approve
            cmd = [
                qwen_path,
                task_description,
                '-y'
            ]
            
            # Run Qwen Code
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                cwd=str(self.vault_path),  # Run from vault root
                timeout=300,  # 5 minute timeout per iteration
                env=self._get_extended_env()  # Use extended PATH
            )
            
            output = result.stdout + result.stderr
            
            # Check for completion phrases
            output_lower = output.lower()
            is_complete = any(phrase.lower() in output_lower for phrase in self.COMPLETION_PHRASES)
            
            if result.returncode == 0:
                if is_complete:
                    self.logger.info("Qwen Code completed task successfully")
                    return True, output
                else:
                    self.logger.warning("Qwen Code ran but didn't indicate completion")
                    return False, output
            else:
                self.logger.error(f"Qwen Code failed: {result.stderr}")
                return False, output
                
        except subprocess.TimeoutExpired:
            self.logger.error("Qwen Code execution timed out")
            return False, "Timeout expired"
        except Exception as e:
            self.logger.error(f"Error executing with Qwen Code: {e}")
            return False, str(e)
    
    def _find_qwen_executable(self) -> Optional[str]:
        """
        Find Qwen Code executable.
        
        Returns:
            Path to qwen executable or None
        """
        # Common locations
        possible_paths = [
            'qwen',  # In PATH
            'qwen.cmd',  # Windows CMD file
            str(Path.home() / 'AppData/Roaming/npm/qwen.cmd'),
            str(Path.home() / 'AppData/Roaming/npm/qwen'),
            str(Path.home() / 'AppData/Local/npm/qwen.cmd'),
            str(Path.home() / 'scoop/shims/qwen.cmd'),
            'C:/Program Files/qwen/qwen.cmd',
        ]
        
        for path in possible_paths:
            if Path(path).exists():
                return path
        
        # Try to find in PATH
        try:
            result = subprocess.run(['where', 'qwen'], capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')
                if lines:
                    return lines[0].strip()
        except:
            pass
        
        return None
    
    def _get_extended_env(self) -> Dict:
        """
        Get extended environment with additional PATHs.
        
        Returns:
            Environment dict with extended PATH
        """
        import os
        env = os.environ.copy()
        
        # Add npm global bin directory to PATH
        npm_path = str(Path.home() / 'AppData/Roaming/npm')
        if npm_path not in env.get('PATH', ''):
            env['PATH'] = npm_path + ';' + env.get('PATH', '')
        
        return env
    
    def ralph_wiggum_loop(self, task_description: str) -> bool:
        """
        Ralph Wiggum persistence loop - keeps executing until task is complete.
        
        Args:
            task_description: Task to execute
            
        Returns:
            True if task completed successfully
        """
        self.logger.info("Starting Ralph Wiggum loop...")
        
        for iteration in range(1, self.MAX_ITERATIONS + 1):
            self.logger.info(f"=== Iteration {iteration}/{self.MAX_ITERATIONS} ===")
            
            # Execute with Qwen Code
            success, output = self.execute_with_qwen(task_description, iteration)
            
            if success:
                self.logger.info(f"Task completed in iteration {iteration}")
                return True
            
            # Check if files moved to Done (alternative completion detection)
            if self._check_files_moved_to_done():
                self.logger.info("Task files moved to Done/ - considering complete")
                return True
            
            # Check max iterations
            if iteration >= self.MAX_ITERATIONS:
                self.logger.error(f"Max iterations ({self.MAX_ITERATIONS}) reached. Task may be stuck.")
                return False
            
            # Wait before retry
            self.logger.info("Waiting 10 seconds before retry...")
            time.sleep(10)
        
        return False
    
    def _check_files_moved_to_done(self) -> bool:
        """
        Check if task files have been moved to Done/.
        
        Returns:
            True if files moved
        """
        # Check if Needs_Action is empty (excluding subfolders)
        main_files = list(self.needs_action.glob('*.md'))
        if len(main_files) == 0:
            return True
        
        return False
    
    def _add_action_required_marker(self, file: Path) -> bool:
        """
        Add ACTION REQUIRED marker to email files that need replies.
        
        Args:
            file: Path to email file
            
        Returns:
            True if marker was added
        """
        try:
            content = file.read_text(encoding='utf-8')
            
            # Only process email files
            if 'type: email' not in content:
                return False
                
            # Check if already has ACTION REQUIRED
            if 'ACTION REQUIRED' in content:
                self.logger.info(f"Email {file.name} already has ACTION REQUIRED marker")
                return False
            
            # Check if email needs a reply (look for question marks or reply indicators)
            needs_reply = False
            
            # Common reply indicators
            reply_indicators = [
                '?',
                'please reply',
                'please respond',
                'get back to me',
                'let me know',
                'waiting for',
                'need your',
                'can you',
                'could you',
                'will you',
                'reply to',
                'respond to',
                'answer',
                'question',
            ]
            
            content_lower = content.lower()
            for indicator in reply_indicators:
                if indicator in content_lower:
                    needs_reply = True
                    self.logger.info(f"Email {file.name} needs reply (detected: '{indicator}')")
                    break
            
            if not needs_reply:
                self.logger.info(f"Email {file.name} doesn't appear to need a reply, skipping")
                return False
            
            # Add ACTION REQUIRED marker to User Notes Section
            old_notes = "**User Notes Section:**\n_Add your notes and instructions here."
            new_notes = """**User Notes Section:**
**ACTION REQUIRED: Send email reply**

---
[AI Auto-Detected: This email appears to need a reply]
---

[Add your reply text here - the AI will draft the email based on your instructions]"""
            
            if old_notes in content:
                content = content.replace(old_notes, new_notes)
                
                # Write updated content
                file.write_text(content, encoding='utf-8')
                self.logger.info(f"Added ACTION REQUIRED marker to {file.name}")
                return True
            else:
                self.logger.warning(f"Could not find User Notes Section in {file.name}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error adding ACTION REQUIRED marker: {e}")
            return False

    def move_to_done(self, files: List[Path]) -> bool:
        """
        Move processed files to Done/ folder.

        Args:
            files: List of files to move

        Returns:
            True if successful
        """
        try:
            for file in files:
                try:
                    # Determine destination subfolder
                    if 'email' in str(file):
                        # Add ACTION REQUIRED marker before moving
                        self._add_action_required_marker(file)
                        dest_folder = self.done / 'email'
                    elif 'whatsapp' in str(file):
                        dest_folder = self.done / 'whatsapp'
                    elif 'file' in str(file).lower():
                        dest_folder = self.done / 'files'
                    else:
                        dest_folder = self.done / 'tasks'

                    dest_folder.mkdir(parents=True, exist_ok=True)

                    # Move file
                    dest_file = dest_folder / file.name
                    shutil.move(str(file), str(dest_file))

                    self.logger.info(f"Moved {file.name} to Done/")

                except Exception as e:
                    self.logger.error(f"Error moving {file.name}: {e}")

            return True

        except Exception as e:
            self.logger.error(f"Error moving files to Done: {e}")
            return False
    
    def update_dashboard(self, tasks_completed: int):
        """
        Update Dashboard.md with latest activity.
        
        Args:
            tasks_completed: Number of tasks completed
        """
        try:
            dashboard_file = self.vault_path / 'Dashboard.md'
            
            if not dashboard_file.exists():
                self.logger.warning("Dashboard.md not found")
                return
            
            content = dashboard_file.read_text(encoding='utf-8')
            
            # Add activity entry
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
            activity_entry = f"- [{timestamp}] Auto Executor completed {tasks_completed} task(s)\n"
            
            # Find "Recent Activity" section and add entry
            if '## Recent Activity' in content:
                content = content.replace(
                    '## Recent Activity',
                    f'## Recent Activity\n{activity_entry}'
                )
            else:
                # Add section if not exists
                content += f"\n## Recent Activity\n{activity_entry}"
            
            # Update last_updated
            if 'last_updated:' in content:
                content = content.replace(
                    f'last_updated: {content.split("last_updated: ")[1].split(chr(10))[0].strip()}',
                    f'last_updated: {datetime.now().isoformat()}'
                )
            
            dashboard_file.write_text(content, encoding='utf-8')
            self.logger.info("Dashboard updated")
            
        except Exception as e:
            self.logger.error(f"Error updating dashboard: {e}")
    
    def _log_action(self, action_type: str, files: List[Path], success: bool):
        """Create audit log entry."""
        try:
            log_file = self.logs_dir / f"{datetime.now().strftime('%Y-%m-%d')}.json"
            
            if log_file.exists():
                logs = json.loads(log_file.read_text())
            else:
                logs = []
            
            entry = {
                "timestamp": datetime.now().isoformat(),
                "action_type": action_type,
                "actor": "auto_executor",
                "target": [f.name for f in files],
                "parameters": {
                    "files_count": len(files),
                    "dry_run": self.dry_run
                },
                "result": "success" if success else "failed"
            }
            
            logs.append(entry)
            log_file.write_text(json.dumps(logs, indent=2))
            
        except Exception as e:
            self.logger.error(f"Error logging action: {e}")
    
    def execute_all_tasks(self):
        """Execute all pending tasks."""
        self.logger.info("=== Auto Executor Starting ===")

        if self.dry_run:
            self.logger.info("DRY RUN MODE - No actions will be executed")

        # Step 1: Check for files to process
        files_to_process = self.check_needs_action()

        if not files_to_process:
            self.logger.info("No tasks to process")
            return

        # Step 2: Run orchestrator
        self.run_orchestrator()

        # Step 3: Run plan generator
        self.run_plan_generator()

        # Step 4: Check current task and execute
        task_description = self.check_current_task()

        if task_description:
            # Remove non-ASCII characters for safe logging
            safe_description = task_description[:100].encode('ascii', errors='replace').decode('ascii')
            self.logger.info(f"Task description: {safe_description}...")

            # Execute with Ralph Wiggum loop
            success = self.ralph_wiggum_loop(task_description)

            if success:
                self.logger.info("Task execution completed successfully")

                # Move files to Done
                self.move_to_done(files_to_process)

                # Mark as executed
                for file in files_to_process:
                    self.executed_tasks.add(file.name)
                self._save_executed_cache()

                # Update dashboard
                self.update_dashboard(len(files_to_process))

                # Log action
                self._log_action('auto_execute', files_to_process, True)
                
                # Step 5: Run approval creator (NEW - creates approval requests from plans)
                self.logger.info("Running approval creator...")
                self.run_approval_creator()
            else:
                self.logger.error("Task execution failed or timed out")
                self._log_action('auto_execute', files_to_process, False)
        else:
            self.logger.warning("No current_task.md found after running orchestrator")

        self.logger.info("=== Auto Executor Complete ===")
    
    def run(self, once: bool = False):
        """
        Run auto executor.
        
        Args:
            once: If True, run once and exit
        """
        self.logger.info("Starting Auto Executor")
        
        try:
            while True:
                # Execute all pending tasks
                self.execute_all_tasks()
                
                if once:
                    break
                
                # Wait 5 minutes
                self.logger.info("Sleeping for 5 minutes")
                time.sleep(300)
                
        except KeyboardInterrupt:
            self.logger.info("Auto Executor stopped by user")
        except Exception as e:
            self.logger.error(f"Auto Executor error: {e}")


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Auto Executor for AI Employee')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--dry-run', action='store_true',
                       help='Don\'t execute actions, just log')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--test', action='store_true',
                       help='Run tests')
    
    args = parser.parse_args()
    
    # Create executor
    executor = AutoExecutor(
        vault_path=args.vault,
        dry_run=args.dry_run
    )
    
    if args.test:
        print("Running Auto Executor tests...")
        # Test 1: Check vault paths
        assert executor.needs_action.exists(), "Needs_Action folder missing"
        assert executor.plans.exists(), "Plans folder missing"
        assert executor.done.exists(), "Done folder missing"
        print("[OK] All paths exist")
        
        # Test 2: Check needs_action
        files = executor.check_needs_action()
        print(f"[OK] Found {len(files)} files to process")
        
        # Test 3: Check Qwen Code availability
        qwen_path = executor._find_qwen_executable()
        if qwen_path:
            print(f"[OK] Qwen Code found: {qwen_path}")
        else:
            print("[WARNING] Qwen Code not found")
            print("  Install with: npm install -g @anthropic-ai/qwen-code")
            print("  Or check if it's at: %APPDATA%\\npm\\qwen.cmd")
        
        print("\n[OK] All tests completed")
        return
    
    # Run executor
    executor.run(once=args.once)


if __name__ == '__main__':
    main()
