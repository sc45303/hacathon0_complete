"""
Orchestrator for AI Employee - Bronze Tier

This script orchestrates the AI Employee workflow:
1. Checks /Needs_Action folder for pending items
2. Triggers Qwen Code to process items
3. Updates Dashboard.md with activity
4. Manages the Ralph Wiggum persistence loop

Bronze Tier: Basic orchestration with file-based triggering
"""

import subprocess
import logging
from pathlib import Path
from datetime import datetime
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/orchestrator.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger('Orchestrator')


class Orchestrator:
    """
    Orchestrates the AI Employee workflow.

    Bronze Tier Implementation:
    - Monitors /Needs_Action folder
    - Triggers Qwen Code for processing
    - Updates Dashboard.md
    - Logs all activities
    """
    
    def __init__(self, vault_path: str):
        """
        Initialize the orchestrator.
        
        Args:
            vault_path: Path to the Obsidian vault root
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.done = self.vault_path / 'Done'
        self.plans = self.vault_path / 'Plans'
        self.logs = self.vault_path / 'Logs'
        self.dashboard = self.vault_path / 'Dashboard.md'
        
        # Ensure folders exist
        for folder in [self.needs_action, self.done, self.plans, self.logs]:
            folder.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Orchestrator initialized")
        logger.info(f"Vault: {self.vault_path}")
    
    def get_pending_items(self) -> list:
        """
        Get all .md files in /Needs_Action that need processing.
        Prioritizes: EMAIL_* > WHATSAPP_* > FILE_*

        Returns:
            List of Path objects for pending items
        """
        try:
            pending = []
            
            # First check email/ subfolder (highest priority)
            email_folder = self.needs_action / 'email'
            if email_folder.exists():
                email_files = [f for f in email_folder.iterdir() if f.is_file() and f.suffix == '.md']
                pending.extend(email_files)
            
            # Then check whatsapp/ subfolder
            whatsapp_folder = self.needs_action / 'whatsapp'
            if whatsapp_folder.exists():
                whatsapp_files = [f for f in whatsapp_folder.iterdir() if f.is_file() and f.suffix == '.md']
                pending.extend(whatsapp_files)
            
            # Then check main Needs_Action folder for EMAIL_*, WHATSAPP_*, FILE_*
            main_files = [f for f in self.needs_action.iterdir()
                         if f.is_file() and f.suffix == '.md' 
                         and ('EMAIL_' in f.name or 'WHATSAPP_' in f.name or 'FILE_' in f.name)]
            pending.extend(main_files)
            
            return pending
        except Exception as e:
            logger.error(f"Error getting pending items: {e}")
            return []
    
    def count_pending_items(self) -> int:
        """Count total pending items in Needs_Action."""
        try:
            count = len([f for f in self.needs_action.iterdir() if f.is_file()])
            return count
        except Exception as e:
            logger.error(f"Error counting pending items: {e}")
            return 0
    
    def update_dashboard(self, action: str, details: str = ""):
        """
        Update Dashboard.md with recent activity.
        
        Args:
            action: Description of the action taken
            details: Additional details (optional)
        """
        try:
            if not self.dashboard.exists():
                logger.warning("Dashboard.md not found")
                return
            
            content = self.dashboard.read_text(encoding='utf-8')
            
            # Add activity to Recent Activity section
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
            activity_line = f"- [{timestamp}] {action}"
            
            # Find the "## Recent Activity" section and add after it
            lines = content.split('\n')
            new_lines = []
            added = False
            
            for i, line in enumerate(lines):
                new_lines.append(line)
                if line.startswith('## Recent Activity') and not added:
                    new_lines.append(activity_line)
                    added = True
            
            if added:
                self.dashboard.write_text('\n'.join(new_lines), encoding='utf-8')
                logger.info(f"Dashboard updated: {action}")
            else:
                logger.warning("Could not find Recent Activity section in Dashboard")
                
        except Exception as e:
            logger.error(f"Error updating dashboard: {e}")
    
    def trigger_qwen(self, task: str, max_iterations: int = 5):
        """
        Trigger Qwen Code to process a task.

        Args:
            task: Description of the task to process
            max_iterations: Maximum Ralph Wiggum loop iterations
        """
        try:
            logger.info(f"Triggering Qwen Code for task: {task}")

            # Build the Qwen command
            # Note: This assumes Qwen Code is installed and in PATH
            qwen_prompt = f"""Process the following task according to the Company Handbook:

{task}

Follow these steps:
1. Read all files in /Needs_Action
2. Create a Plan.md for multi-step tasks
3. Request approval for actions requiring human review
4. Execute approved actions
5. Move completed items to /Done
6. Update Dashboard.md

Remember:
- This is Bronze Tier - draft only, no auto-send
- Always request approval for sensitive actions
- Log all decisions
- When task is complete, output: <promise>TASK_COMPLETE</promise>"""

            # Write prompt to a temporary file for Qwen to read
            prompt_file = self.vault_path / 'current_task.md'
            prompt_file.write_text(f"# Current Task\n\n{task}\n\n## Instructions\n\n{qwen_prompt}",
                                  encoding='utf-8')

            # Log the action
            self.log_action('qwen_trigger', task, 'pending')

            logger.info(f"Task file created: {prompt_file.name}")
            logger.info(f"Manual trigger required - Use one of these options:")
            logger.info(f"  Option 1 (Qwen CLI): qwen \"Read current_task.md and process the task\"")
            logger.info(f"  Option 2 (Interactive): qwen -i \"Read current_task.md and process the task\"")
            logger.info(f"  Option 3 (Web): Go to https://chat.qwen.ai/ and paste content of current_task.md")
            logger.info(f"  Option 4 (Manual): Follow instructions in Company_Handbook.md")

            # Note: In Bronze Tier, we create the task file but require manual Qwen trigger
            # This is because Qwen Code interactive mode needs user presence
            self.update_dashboard(f"Task queued for Qwen: {task[:50]}...")

            return True

        except Exception as e:
            logger.error(f"Error triggering Qwen: {e}")
            self.log_action('qwen_trigger', task, 'failed', str(e))
            return False
    
    def log_action(self, action_type: str, details: str, status: str, result: str = ""):
        """
        Log an action to the audit log.

        Args:
            action_type: Type of action (e.g., 'file_process', 'qwen_trigger')
            details: Description of what was done
            status: success, failed, pending
            result: Outcome details (optional)
        """
        try:
            today = datetime.now().strftime('%Y-%m-%d')
            log_file = self.logs / f"{today}.json"
            
            # Load existing logs or create new
            if log_file.exists():
                logs = json.loads(log_file.read_text(encoding='utf-8'))
            else:
                logs = []
            
            # Add new log entry
            log_entry = {
                "timestamp": datetime.now().isoformat(),
                "action_type": action_type,
                "actor": "orchestrator",
                "details": details,
                "status": status,
                "result": result,
                "tier": "bronze"
            }
            logs.append(log_entry)
            
            # Save logs
            log_file.write_text(json.dumps(logs, indent=2), encoding='utf-8')
            
        except Exception as e:
            logger.error(f"Error logging action: {e}")
    
    def process_all_pending(self):
        """
        Process all pending items in /Needs_Action.

        Bronze Tier: Creates task file for manual Qwen trigger.
        """
        pending = self.get_pending_items()

        if not pending:
            logger.info("No pending items to process")
            return

        logger.info(f"Found {len(pending)} pending item(s)")

        # Create consolidated task
        task = f"Process {len(pending)} pending item(s) in /Needs_Action folder"

        # List the items
        for item in pending:
            task += f"\n- {item.name}"

        # Trigger Qwen
        success = self.trigger_qwen(task)

        if success:
            self.update_dashboard(f"Processing {len(pending)} pending item(s)")
            logger.info(f"Task created for {len(pending)} item(s)")
        else:
            logger.error("Failed to create task")
    
    def run_once(self):
        """
        Run one orchestration cycle.
        
        Bronze Tier: Check for pending items and create task file.
        """
        try:
            logger.info("Running orchestration cycle")
            
            # Count pending items
            count = self.count_pending_items()
            self.update_dashboard(f"Pending tasks: {count}")
            
            # Process if items exist
            if count > 0:
                self.process_all_pending()
            else:
                logger.info("No work to do")
            
            return True
            
        except Exception as e:
            logger.error(f"Error in orchestration cycle: {e}")
            return False
    
    def run_continuous(self, check_interval: int = 60):
        """
        Run continuous orchestration loop.
        
        Args:
            check_interval: Seconds between checks (default: 60)
        """
        import time
        
        logger.info(f"Starting continuous orchestration (interval: {check_interval}s)")
        
        try:
            while True:
                self.run_once()
                time.sleep(check_interval)
        except KeyboardInterrupt:
            logger.info("Orchestrator stopped by user")


def main():
    """
    Entry point for the orchestrator.

    Usage:
        python orchestrator.py [vault_path] [--continuous] [--interval SECONDS]
    
    If vault_path not provided, uses parent directory (for running from scripts folder).
    """
    import sys

    # Parse arguments
    vault_path = None
    continuous = False
    interval = 60

    if len(sys.argv) > 1:
        if sys.argv[1] == '--help':
            print("""
Orchestrator for AI Employee - Bronze Tier

Usage:
    python orchestrator.py [vault_path] [--continuous] [--interval SECONDS]

Options:
    vault_path      Path to Obsidian vault (default: parent directory)
    --continuous    Run continuously instead of once
    --interval      Seconds between checks (default: 60)
    --help          Show this help message
""")
            return

        vault_path = sys.argv[1]

    # Default to parent directory if no path specified
    if vault_path is None:
        vault_path = '..'
        print(f"[INFO] No vault path specified, using parent directory: {vault_path}")
        print(f"[INFO] To use a different path, run: python orchestrator.py <path>")

    if '--continuous' in sys.argv:
        continuous = True

    if '--interval' in sys.argv:
        try:
            interval = int(sys.argv[sys.argv.index('--interval') + 1])
        except (IndexError, ValueError):
            pass

    # Create orchestrator
    orchestrator = Orchestrator(vault_path)

    # Run
    if continuous:
        orchestrator.run_continuous(interval)
    else:
        orchestrator.run_once()


if __name__ == '__main__':
    main()
