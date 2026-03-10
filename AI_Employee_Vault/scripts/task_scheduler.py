"""
Task Scheduler - Windows Task Scheduler integration
Creates and manages scheduled tasks for AI Employee operations
"""

import os
import sys
import subprocess
import logging
import json
from pathlib import Path
from datetime import datetime, timedelta
from typing import List, Dict, Optional


class TaskScheduler:
    """Windows Task Scheduler integration for AI Employee."""
    
    # Task definitions
    TASKS = {
        'orchestrator': {
            'name': 'AI_Employee_Orchestrator',
            'script': 'orchestrator.py',
            'description': 'AI Employee Orchestrator - Processes incoming items every 5 minutes',
            'schedule': '*/5 * * * *',  # Every 5 minutes
            'priority': 'High',
        },
        'daily_briefing': {
            'name': 'AI_Employee_Daily_Briefing',
            'script': 'daily_briefing.py',
            'description': 'AI Employee Daily Briefing - Generates morning CEO briefing at 8 AM',
            'schedule': '0 8 * * *',  # 8:00 AM daily
            'priority': 'Normal',
        },
        'weekly_audit': {
            'name': 'AI_Employee_Weekly_Audit',
            'script': 'weekly_audit.py',
            'description': 'AI Employee Weekly Audit - Business audit on Sunday 10 PM',
            'schedule': '0 22 * * 0',  # Sunday 10:00 PM
            'priority': 'Normal',
        },
        'monthly_review': {
            'name': 'AI_Employee_Monthly_Review',
            'script': 'monthly_review.py',
            'description': 'AI Employee Monthly Review - 1st of month at 9 AM',
            'schedule': '0 9 1 * *',  # 1st of month, 9:00 AM
            'priority': 'Normal',
        },
        'health_check': {
            'name': 'AI_Employee_Health_Check',
            'script': 'health_check.py',
            'description': 'AI Employee Health Check - Monitors watchers every hour',
            'schedule': '0 * * * *',  # Every hour
            'priority': 'Low',
        },
        'gmail_watcher': {
            'name': 'AI_Employee_Gmail_Watcher',
            'script': 'gmail_watcher.py',
            'description': 'AI Employee Gmail Watcher - Continuous Gmail monitoring',
            'schedule': 'At startup',
            'priority': 'High',
        },
        'approval_processor': {
            'name': 'AI_Employee_Approval_Processor',
            'script': 'approval_processor.py',
            'description': 'AI Employee Approval Processor - Continuous approval processing',
            'schedule': 'At startup',
            'priority': 'High',
        },
    }
    
    def __init__(self, vault_path: str):
        """
        Initialize Task Scheduler.
        
        Args:
            vault_path: Path to AI Employee vault
        """
        self.vault_path = Path(vault_path)
        self.scripts_dir = self.vault_path / 'scripts'
        
        # Find Python executable
        self.python_exe = sys.executable
        
        # Setup logging
        self.logs_dir = self.vault_path / 'Logs'
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        self._setup_logging()
    
    def _setup_logging(self):
        """Setup logging to file and console."""
        log_file = self.logs_dir / 'task_scheduler.log'
        
        # Create logger
        self.logger = logging.getLogger('TaskScheduler')
        self.logger.setLevel(logging.INFO)
        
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
        
        # Avoid duplicate handlers
        if not self.logger.handlers:
            self.logger.addHandler(fh)
            self.logger.addHandler(ch)
    
    def _get_task_xml(self, task_key: str) -> str:
        """
        Generate XML for task definition.
        
        Args:
            task_key: Task key from TASKS dict
            
        Returns:
            XML task definition
        """
        task = self.TASKS.get(task_key)
        if not task:
            raise ValueError(f"Unknown task: {task_key}")
        
        # Get script path
        script_path = self.scripts_dir / task['script']
        
        # Generate unique ID
        import uuid
        task_id = str(uuid.uuid4()).upper()
        
        # Start boundary (today)
        start_boundary = datetime.now().replace(hour=0, minute=0, second=0).isoformat()
        
        # Build XML based on schedule
        if task_key == 'orchestrator':
            repetition = """<Repetition>
        <Interval>PT5M</Interval>
        <StopAtDurationEnd>false</StopAtDurationEnd>
      </Repetition>"""
            triggers = f"""<TimeTrigger>
      {repetition}
      <StartBoundary>{start_boundary}</StartBoundary>
      <Enabled>true</Enabled>
    </TimeTrigger>"""
        elif task_key == 'daily_briefing':
            triggers = f"""<TimeTrigger>
      <StartBoundary>{start_boundary.replace('T00:00:00', 'T08:00:00')}</StartBoundary>
      <ScheduleByDay>
        <DaysInterval>1</DaysInterval>
      </ScheduleByDay>
      <Enabled>true</Enabled>
    </TimeTrigger>"""
        elif task_key == 'weekly_audit':
            triggers = f"""<TimeTrigger>
      <StartBoundary>{start_boundary.replace('T00:00:00', 'T22:00:00')}</StartBoundary>
      <ScheduleByWeek>
        <DaysOfWeek>
          <Sunday />
        </DaysOfWeek>
        <WeeksInterval>1</WeeksInterval>
      </ScheduleByWeek>
      <Enabled>true</Enabled>
    </TimeTrigger>"""
        elif task_key == 'monthly_review':
            triggers = f"""<TimeTrigger>
      <StartBoundary>{start_boundary.replace('T00:00:00', 'T09:00:00')}</StartBoundary>
      <ScheduleByMonth>
        <DaysOfMonth>
          <Day>1</Day>
        </DaysOfMonth>
        <MonthsInterval>1</MonthsInterval>
      </ScheduleByMonth>
      <Enabled>true</Enabled>
    </TimeTrigger>"""
        elif task_key == 'health_check':
            repetition = """<Repetition>
        <Interval>PT1H</Interval>
        <StopAtDurationEnd>false</StopAtDurationEnd>
      </Repetition>"""
            triggers = f"""<TimeTrigger>
      {repetition}
      <StartBoundary>{start_boundary}</StartBoundary>
      <Enabled>true</Enabled>
    </TimeTrigger>"""
        else:
            # For startup tasks
            triggers = """<BootTrigger>
      <Enabled>true</Enabled>
    </BootTrigger>"""
        
        # Priority mapping
        priority_map = {'High': '7', 'Normal': '8', 'Low': '9'}
        priority = priority_map.get(task.get('priority', 'Normal'), '8')
        
        xml = f"""<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Date>{datetime.now().isoformat()}</Date>
    <Author>{os.getlogin() if hasattr(os, 'getlogin') else 'AI Employee'}</Author>
    <Description>{task['description']}</Description>
    <URI>\\{task['name']}</URI>
  </RegistrationInfo>
  <Triggers>
    {triggers}
  </Triggers>
  <Principals>
    <Principal id="Author">
      <UserId>S-1-5-18</UserId>
      <RunLevel>HighestAvailable</RunLevel>
    </Principal>
  </Principals>
  <Settings>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <AllowHardTerminate>true</AllowHardTerminate>
    <StartWhenAvailable>true</StartWhenAvailable>
    <RunOnlyIfNetworkAvailable>false</RunOnlyIfNetworkAvailable>
    <IdleSettings>
      <StopOnIdleEnd>false</StopOnIdleEnd>
      <RestartOnIdle>false</RestartOnIdle>
    </IdleSettings>
    <AllowStartOnDemand>true</AllowStartOnDemand>
    <Enabled>true</Enabled>
    <Hidden>false</Hidden>
    <RunOnlyIfIdle>false</RunOnlyIfIdle>
    <WakeToRun>true</WakeToRun>
    <ExecutionTimeLimit>PT72H</ExecutionTimeLimit>
    <Priority>{priority}</Priority>
  </Settings>
  <Actions Context="Author">
    <Exec>
      <Command>"{self.python_exe}"</Command>
      <Arguments>"{script_path}"</Arguments>
      <WorkingDirectory>"{self.scripts_dir}"</WorkingDirectory>
    </Exec>
  </Actions>
</Task>
"""
        return xml
    
    def create_task(self, task_key: str) -> bool:
        """
        Create scheduled task.
        
        Args:
            task_key: Task key from TASKS dict
            
        Returns:
            True if successful
        """
        try:
            task = self.TASKS.get(task_key)
            if not task:
                self.logger.error(f"Unknown task: {task_key}")
                return False
            
            # Generate XML
            xml_content = self._get_task_xml(task_key)
            
            # Save to temp file
            import tempfile
            temp_file = Path(tempfile.gettempdir()) / f"{task['name']}.xml"
            temp_file.write_text(xml_content, encoding='utf-16')
            
            # Create task using schtasks
            cmd = [
                'schtasks', '/Create',
                '/TN', task['name'],
                '/XML', str(temp_file),
                '/F'  # Force overwrite if exists
            ]
            
            self.logger.info(f"Creating task: {task['name']}")
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            # Cleanup temp file
            temp_file.unlink()
            
            if result.returncode == 0:
                self.logger.info(f"Task created: {task['name']}")
                return True
            else:
                self.logger.error(f"Failed to create task: {result.stderr}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error creating task: {e}")
            return False
    
    def delete_task(self, task_name: str) -> bool:
        """
        Delete scheduled task.
        
        Args:
            task_name: Task name
            
        Returns:
            True if successful
        """
        try:
            cmd = ['schtasks', '/Delete', '/TN', task_name, '/F']
            
            self.logger.info(f"Deleting task: {task_name}")
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.logger.info(f"Task deleted: {task_name}")
                return True
            else:
                self.logger.error(f"Failed to delete task: {result.stderr}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error deleting task: {e}")
            return False
    
    def run_task(self, task_name: str) -> bool:
        """
        Run task manually.
        
        Args:
            task_name: Task name
            
        Returns:
            True if successful
        """
        try:
            cmd = ['schtasks', '/Run', '/TN', task_name]
            
            self.logger.info(f"Running task: {task_name}")
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.logger.info(f"Task started: {task_name}")
                return True
            else:
                self.logger.error(f"Failed to run task: {result.stderr}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error running task: {e}")
            return False
    
    def disable_task(self, task_name: str) -> bool:
        """
        Disable task.
        
        Args:
            task_name: Task name
            
        Returns:
            True if successful
        """
        try:
            cmd = ['schtasks', '/Change', '/TN', task_name, '/Disable']
            
            self.logger.info(f"Disabling task: {task_name}")
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.logger.info(f"Task disabled: {task_name}")
                return True
            else:
                self.logger.error(f"Failed to disable task: {result.stderr}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error disabling task: {e}")
            return False
    
    def enable_task(self, task_name: str) -> bool:
        """
        Enable task.
        
        Args:
            task_name: Task name
            
        Returns:
            True if successful
        """
        try:
            cmd = ['schtasks', '/Change', '/TN', task_name, '/Enable']
            
            self.logger.info(f"Enabling task: {task_name}")
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                self.logger.info(f"Task enabled: {task_name}")
                return True
            else:
                self.logger.error(f"Failed to enable task: {result.stderr}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error enabling task: {e}")
            return False
    
    def list_tasks(self) -> List[Dict]:
        """
        List all AI Employee tasks.
        
        Returns:
            List of task info dicts
        """
        try:
            # Query all tasks
            cmd = ['schtasks', '/Query', '/FO', 'CSV', '/V']
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            tasks = []
            for line in result.stdout.split('\n')[1:]:  # Skip header
                if line.startswith('"AI_Employee_'):
                    parts = line.split('","')
                    if len(parts) >= 10:
                        tasks.append({
                            'name': parts[0].strip('"'),
                            'status': parts[4].strip('"'),
                            'last_run': parts[7].strip('"'),
                            'next_run': parts[8].strip('"'),
                        })
            
            return tasks
            
        except Exception as e:
            self.logger.error(f"Error listing tasks: {e}")
            return []
    
    def view_task(self, task_name: str) -> Optional[Dict]:
        """
        View task details.
        
        Args:
            task_name: Task name
            
        Returns:
            Task info dict or None
        """
        try:
            cmd = ['schtasks', '/Query', '/TN', task_name, '/FO', 'CSV', '/V']
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')
                if len(lines) >= 2:
                    parts = lines[1].split('","')
                    return {
                        'name': parts[0].strip('"'),
                        'status': parts[4].strip('"'),
                        'last_run': parts[7].strip('"'),
                        'next_run': parts[8].strip('"'),
                        'task_to_run': parts[9].strip('"'),
                    }
            
            return None
            
        except Exception as e:
            self.logger.error(f"Error viewing task: {e}")
            return None
    
    def setup_all(self) -> bool:
        """
        Setup all scheduled tasks.
        
        Returns:
            True if all successful
        """
        self.logger.info("Setting up all AI Employee scheduled tasks...")
        
        success_count = 0
        total = len(self.TASKS)
        
        for task_key, task_info in self.TASKS.items():
            print(f"[{success_count + 1}/{total}] Creating {task_info['name']}... ", end='')
            if self.create_task(task_key):
                print('✓')
                success_count += 1
            else:
                print('✗')
        
        print(f"\nSetup complete: {success_count}/{total} tasks created")
        return success_count == total
    
    def test_all(self) -> bool:
        """
        Test all tasks.
        
        Returns:
            True if all tests pass
        """
        self.logger.info("Testing all scheduled tasks...")
        
        # Check Python executable
        print(f"Python executable: {self.python_exe}")
        if not Path(self.python_exe).exists():
            print("✗ Python executable not found")
            return False
        print("✓ Python executable found")
        
        # Check scripts exist
        print("\nChecking scripts:")
        all_exist = True
        for task_key, task_info in self.TASKS.items():
            script_path = self.scripts_dir / task_info['script']
            exists = script_path.exists()
            status = '✓' if exists else '✗'
            print(f"  {status} {task_info['script']}")
            if not exists:
                all_exist = False
        
        return all_exist


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Windows Task Scheduler for AI Employee')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--setup-all', action='store_true',
                       help='Setup all scheduled tasks')
    parser.add_argument('--setup-orchestrator', action='store_true',
                       help='Setup orchestrator task')
    parser.add_argument('--setup-daily-briefing', action='store_true',
                       help='Setup daily briefing task')
    parser.add_argument('--setup-weekly-audit', action='store_true',
                       help='Setup weekly audit task')
    parser.add_argument('--setup-monthly-review', action='store_true',
                       help='Setup monthly review task')
    parser.add_argument('--setup-health-check', action='store_true',
                       help='Setup health check task')
    parser.add_argument('--list', action='store_true',
                       help='List all AI Employee tasks')
    parser.add_argument('--view-task', type=str, metavar='TASK_NAME',
                       help='View specific task details')
    parser.add_argument('--run-task', type=str, metavar='TASK_NAME',
                       help='Run task manually')
    parser.add_argument('--disable-task', type=str, metavar='TASK_NAME',
                       help='Disable task')
    parser.add_argument('--enable-task', type=str, metavar='TASK_NAME',
                       help='Enable task')
    parser.add_argument('--delete-task', type=str, metavar='TASK_NAME',
                       help='Delete task')
    parser.add_argument('--test', action='store_true',
                       help='Run tests')
    
    args = parser.parse_args()
    
    # Create scheduler
    scheduler = TaskScheduler(vault_path=args.vault)
    
    if args.test:
        print("Running Task Scheduler tests...")
        if scheduler.test_all():
            print("\n✓ All tests passed")
        else:
            print("\n✗ Some tests failed")
        return
    
    if args.setup_all:
        scheduler.setup_all()
        return
    
    if args.setup_orchestrator:
        scheduler.create_task('orchestrator')
        return
    
    if args.setup_daily_briefing:
        scheduler.create_task('daily_briefing')
        return
    
    if args.setup_weekly_audit:
        scheduler.create_task('weekly_audit')
        return
    
    if args.setup_monthly_review:
        scheduler.create_task('monthly_review')
        return
    
    if args.setup_health_check:
        scheduler.create_task('health_check')
        return
    
    if args.list:
        tasks = scheduler.list_tasks()
        if tasks:
            print("\nAI Employee Scheduled Tasks:\n")
            print(f"{'Task Name':<30} {'Status':<10} {'Last Run':<20} {'Next Run':<20}")
            print("─" * 80)
            for task in tasks:
                print(f"{task['name']:<30} {task['status']:<10} {task['last_run']:<20} {task['next_run']:<20}")
        else:
            print("No AI Employee tasks found")
        return
    
    if args.view_task:
        task = scheduler.view_task(args.view_task)
        if task:
            print(f"\nTask: {task['name']}")
            print(f"Status: {task['status']}")
            print(f"Last Run: {task['last_run']}")
            print(f"Next Run: {task['next_run']}")
        else:
            print(f"Task not found: {args.view_task}")
        return
    
    if args.run_task:
        scheduler.run_task(args.run_task)
        return
    
    if args.disable_task:
        scheduler.disable_task(args.disable_task)
        return
    
    if args.enable_task:
        scheduler.enable_task(args.enable_task)
        return
    
    if args.delete_task:
        scheduler.delete_task(args.delete_task)
        return
    
    # Default: show help
    parser.print_help()


if __name__ == '__main__':
    main()
