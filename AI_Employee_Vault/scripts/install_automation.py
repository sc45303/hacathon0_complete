"""
Install Automation Runner as Windows Task
Creates a scheduled task that runs automation_runner.py continuously
"""

import os
import sys
import subprocess
from pathlib import Path
import win32com.client
import pythoncom


def install_automation_task(vault_path: str):
    """Install automation runner as Windows Task Scheduler task."""
    
    print("=" * 60)
    print("Installing AI Employee Automation as Windows Task")
    print("=" * 60)
    
    # Paths
    vault_path = Path(vault_path)
    scripts_dir = vault_path / 'scripts'
    python_exe = sys.executable
    runner_script = scripts_dir / 'automation_runner.py'
    log_file = scripts_dir / 'logs' / 'automation_runner.log'
    
    # Ensure logs folder exists
    (scripts_dir / 'logs').mkdir(parents=True, exist_ok=True)
    
    print(f"Vault: {vault_path}")
    print(f"Python: {python_exe}")
    print(f"Script: {runner_script}")
    print()
    
    # Task settings
    task_name = "AI_Employee_Complete_Automation"
    task_description = "AI Employee Complete Automation - Runs Gmail Watcher, Auto Executor, and Approval Processor continuously"
    
    # Create batch file to run the automation
    batch_file = scripts_dir / 'run_automation.bat'
    batch_content = f"""@echo off
REM AI Employee Automation Runner
REM This script runs the automation runner continuously

cd /d "{scripts_dir}"
echo Starting AI Employee Automation...
echo Log file: {log_file}
echo.

REM Run automation runner (continuous mode)
"{python_exe}" "{runner_script}" >> "{log_file}" 2>&1

echo Automation stopped.
pause
"""
    batch_file.write_text(batch_content)
    print(f"Created batch file: {batch_file}")
    
    # Create VBScript to run hidden (optional)
    vbs_file = scripts_dir / 'run_automation_hidden.vbs'
    vbs_content = f"""Set objShell = CreateObject("WScript.Shell")
objShell.Run """""{batch_file}""""", 0, False
"""
    vbs_file.write_text(vbs_content)
    print(f"Created VBScript: {vbs_file}")
    
    print()
    print("=" * 60)
    print("INSTALLATION OPTIONS")
    print("=" * 60)
    print()
    print("Option 1: Run at Windows Startup (Recommended)")
    print("-" * 60)
    print("A shortcut will be created in your Startup folder.")
    print("The automation will start automatically when you log in.")
    print()
    
    print("Option 2: Run as Scheduled Task (Advanced)")
    print("-" * 60)
    print("A Windows Task Scheduler task will be created.")
    print("The automation will run at system startup.")
    print()
    
    print("Option 3: Manual Start")
    print("-" * 60)
    print("Just run the batch file manually when needed:")
    print(f"  {batch_file}")
    print()
    
    print("=" * 60)
    print("Which option? (1/2/3)")
    choice = input("Enter choice [1/2/3]: ").strip()
    
    if choice == '1':
        # Add to Windows Startup
        add_to_startup(batch_file, task_name)
    elif choice == '2':
        # Create scheduled task
        create_scheduled_task(batch_file, task_name, task_description)
    elif choice == '3':
        print()
        print("To run manually:")
        print(f"  Double-click: {batch_file}")
        print()
        print("Or run from command line:")
        print(f'  cd "{scripts_dir}"')
        print(f'  python automation_runner.py')
    else:
        print("Invalid choice. Exiting.")
        return
    
    print()
    print("=" * 60)
    print("INSTALLATION COMPLETE!")
    print("=" * 60)
    print()
    print("Next Steps:")
    print("1. Run the automation:")
    print(f"   Double-click: {batch_file}")
    print()
    print("2. Test by sending an email to: sc3078745@gmail.com")
    print()
    print("3. Check logs at:")
    print(f"   {log_file}")
    print()
    print("4. Check Pending_Approval folder for approval requests")
    print()
    print("The automation will:")
    print("  ✓ Check Gmail every 2 minutes")
    print("  ✓ Process emails every 5 minutes")
    print("  ✓ Check approvals every 1 minute")
    print("  ✓ Send approved emails automatically")
    print()


def add_to_startup(batch_file: Path, task_name: str):
    """Add shortcut to Windows Startup folder."""
    
    try:
        # Get Startup folder path
        shell = win32com.client.Dispatch("WScript.Shell")
        startup_folder = shell.SpecialFolders("Startup")
        
        # Create shortcut
        shortcut_path = Path(startup_folder) / f"{task_name}.lnk"
        shortcut = shell.CreateShortCut(str(shortcut_path))
        shortcut.TargetPath = str(batch_file)
        shortcut.WorkingDirectory = str(batch_file.parent)
        shortcut.Description = "AI Employee Automation"
        shortcut.save()
        
        print(f"✓ Added to Startup: {shortcut_path}")
        print()
        print("The automation will start automatically when you log in!")
        
    except Exception as e:
        print(f"Error adding to startup: {e}")
        print()
        print("Manual option: Copy this file to your Startup folder:")
        print(f"  {batch_file}")


def create_scheduled_task(batch_file: Path, task_name: str, task_description: str):
    """Create Windows Task Scheduler task."""
    
    try:
        # Use schtasks command
        cmd = [
            'schtasks', '/Create',
            '/TN', task_name,
            '/TR', f'"{batch_file}"',
            '/RL', 'HIGHEST',
            '/F',
            '/SC', 'ONSTART',
            '/DELAY', '0000:30:00',  # 30 minute delay after boot
            '/RU', 'SYSTEM',
            '/DESC', task_description
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✓ Scheduled Task Created: {task_name}")
            print()
            print("The automation will run at system startup!")
        else:
            print(f"Error creating task: {result.stderr}")
            print()
            print("Try running as Administrator")
            
    except Exception as e:
        print(f"Error creating scheduled task: {e}")


def uninstall_automation_task():
    """Uninstall automation task."""
    
    print("Uninstalling AI Employee Automation...")
    
    task_name = "AI_Employee_Complete_Automation"
    
    try:
        # Delete scheduled task
        cmd = ['schtasks', '/Delete', '/TN', task_name, '/F']
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✓ Scheduled Task Deleted: {task_name}")
        else:
            print(f"Task not found or error: {result.stderr}")
            
    except Exception as e:
        print(f"Error: {e}")
    
    # Remove startup shortcut
    try:
        shell = win32com.client.Dispatch("WScript.Shell")
        startup_folder = shell.SpecialFolders("Startup")
        shortcut_path = Path(startup_folder) / f"{task_name}.lnk"
        
        if shortcut_path.exists():
            shortcut_path.unlink()
            print(f"✓ Startup Shortcut Removed: {shortcut_path}")
        else:
            print("Startup shortcut not found")
            
    except Exception as e:
        print(f"Error removing startup shortcut: {e}")
    
    print("Uninstallation complete!")


if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Install/Uninstall AI Employee Automation')
    parser.add_argument(
        '--vault',
        default=str(Path(__file__).parent.parent),
        help='Path to vault folder'
    )
    parser.add_argument(
        '--uninstall',
        action='store_true',
        help='Uninstall automation task'
    )
    
    args = parser.parse_args()
    
    if args.uninstall:
        uninstall_automation_task()
    else:
        install_automation_task(vault_path=args.vault)
