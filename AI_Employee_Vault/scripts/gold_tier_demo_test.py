#!/usr/bin/env python3
"""
Gold Tier Demo - Complete Feature Test

This script tests ALL Gold Tier features for the hackathon demo.
Run this to verify everything is working before recording your demo video.

Usage:
    python gold_tier_demo_test.py

Output:
    - Test results for each integration
    - Summary of working features
    - List of any failures
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime

# Colors for output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

# Test state
test_results = {
    'passed': [],
    'failed': [],
    'warnings': []
}

def print_header(text):
    """Print section header"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'=' * 80}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{text:^80}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'=' * 80}{Colors.RESET}\n")

def print_subheader(text):
    """Print subsection header"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}--- {text} ---{Colors.RESET}\n")

def print_success(text):
    """Print success message"""
    print(f"{Colors.GREEN}✅ {text}{Colors.RESET}")

def print_error(text):
    """Print error message"""
    print(f"{Colors.RED}❌ {text}{Colors.RESET}")

def print_warning(text):
    """Print warning message"""
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.RESET}")

def print_info(text):
    """Print info message"""
    print(f"{Colors.WHITE}ℹ️  {text}{Colors.RESET}")

def run_test(name, command, expected_strings=None, check_files=None):
    """Run a test command and check results"""
    print_subheader(f"Test: {name}")
    print_info(f"Running: {command}")
    print()
    
    try:
        # Run command
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        output = result.stdout + result.stderr
        
        # Print output
        for line in output.split('\n'):
            if '✅' in line or 'Success' in line or 'working' in line.lower():
                print(f"  {Colors.GREEN}{line}{Colors.RESET}")
            elif '❌' in line or 'Error' in line or 'Failed' in line.lower():
                print(f"  {Colors.RED}{line}{Colors.RESET}")
            elif '⚠️' in line or 'Warning' in line.lower():
                print(f"  {Colors.YELLOW}{line}{Colors.RESET}")
            elif line.strip():
                print(f"  {line}")
        
        # Check for expected strings
        if expected_strings:
            for expected in expected_strings:
                if expected.lower() not in output.lower():
                    print_error(f"Expected string not found: '{expected}'")
                    test_results['failed'].append(f"{name}: Missing '{expected}'")
                    return False
        
        # Check for created files
        if check_files:
            for file_pattern in check_files:
                files = list(Path().glob(file_pattern))
                if files:
                    print_success(f"Created files matching: {file_pattern} ({len(files)} files)")
                else:
                    print_warning(f"No files matching: {file_pattern}")
        
        if result.returncode == 0:
            print_success(f"{name} - PASSED")
            test_results['passed'].append(name)
            return True
        else:
            print_error(f"{name} - FAILED (exit code {result.returncode})")
            test_results['failed'].append(f"{name}: Exit code {result.returncode}")
            return False
            
    except subprocess.TimeoutExpired:
        print_error(f"{name} - TIMEOUT (>30s)")
        test_results['failed'].append(f"{name}: Timeout")
        return False
    except Exception as e:
        print_error(f"{name} - EXCEPTION: {e}")
        test_results['failed'].append(f"{name}: {str(e)}")
        return False

def check_credentials():
    """Check if all credential files exist"""
    print_header("STEP 1: CHECKING CREDENTIALS")
    
    creds_path = Path("AI_Employee_Vault/credentials")
    required_files = [
        "facebook_config.json",
        "gmail_credentials.json",
        "linkedin_credentials.json",
        "twitter_config.json"
    ]
    
    all_exist = True
    for file in required_files:
        filepath = creds_path / file
        if filepath.exists():
            print_success(f"Found: {file}")
            
            # Check if file is not empty
            with open(filepath, 'r') as f:
                content = f.read().strip()
                if not content:
                    print_error(f"Empty file: {file}")
                    all_exist = False
                elif 'null' in content.lower() or '""' in content:
                    print_warning(f"May contain placeholder values: {file}")
        else:
            print_error(f"Missing: {file}")
            all_exist = False
    
    if all_exist:
        print_success("All credential files present!")
        test_results['passed'].append("Credentials Check")
    else:
        test_results['failed'].append("Credentials Check: Missing files")
    
    return all_exist

def check_vault_structure():
    """Check if vault folder structure exists"""
    print_header("STEP 2: CHECKING VAULT STRUCTURE")
    
    vault_path = Path("AI_Employee_Vault")
    required_folders = [
        "Inbox",
        "Needs_Action",
        "Needs_Action/email",
        "Needs_Action/social",
        "Pending_Approval",
        "Approved",
        "Done",
        "Logs",
        "scripts",
        "credentials"
    ]
    
    all_exist = True
    for folder in required_folders:
        folder_path = vault_path / folder
        if folder_path.exists() and folder_path.is_dir():
            print_success(f"Found: {folder}/")
        else:
            print_error(f"Missing: {folder}/")
            all_exist = False
    
    if all_exist:
        print_success("Vault structure complete!")
        test_results['passed'].append("Vault Structure Check")
    else:
        test_results['failed'].append("Vault Structure Check: Missing folders")
    
    return all_exist

def test_facebook_integration():
    """Test Facebook/Instagram integration"""
    print_header("STEP 3: TESTING FACEBOOK INTEGRATION")
    
    script_path = Path("AI_Employee_Vault/scripts/facebook_instagram_watcher.py")
    if not script_path.exists():
        print_error("facebook_instagram_watcher.py not found!")
        test_results['failed'].append("Facebook Integration: Script missing")
        return False
    
    return run_test(
        "Facebook Watcher",
        "python AI_Employee_Vault/scripts/facebook_instagram_watcher.py --once",
        expected_strings=["Authenticated with Facebook Page"],
        check_files=["AI_Employee_Vault/Needs_Action/social/*.md"]
    )

def test_gmail_integration():
    """Test Gmail integration"""
    print_header("STEP 4: TESTING GMAIL INTEGRATION")
    
    script_path = Path("AI_Employee_Vault/scripts/gmail_watcher.py")
    if not script_path.exists():
        print_error("gmail_watcher.py not found!")
        test_results['failed'].append("Gmail Integration: Script missing")
        return False
    
    return run_test(
        "Gmail Watcher",
        "python AI_Employee_Vault/scripts/gmail_watcher.py --once",
        expected_strings=["Authenticated", "Gmail"],
        check_files=["AI_Employee_Vault/Needs_Action/email/*.md"]
    )

def test_linkedin_integration():
    """Test LinkedIn integration"""
    print_header("STEP 5: TESTING LINKEDIN INTEGRATION")
    
    script_path = Path("AI_Employee_Vault/scripts/test_linkedin.py")
    if not script_path.exists():
        print_error("test_linkedin.py not found!")
        test_results['failed'].append("LinkedIn Integration: Script missing")
        return False
    
    return run_test(
        "LinkedIn Test",
        "python AI_Employee_Vault/scripts/test_linkedin.py",
        expected_strings=["LinkedIn", "authentication"]
    )

def test_twitter_integration():
    """Test Twitter/X integration"""
    print_header("STEP 6: TESTING TWITTER INTEGRATION")
    
    script_path = Path("AI_Employee_Vault/scripts/twitter_poster.py")
    if not script_path.exists():
        print_error("twitter_poster.py not found!")
        test_results['failed'].append("Twitter Integration: Script missing")
        return False
    
    return run_test(
        "Twitter Poster",
        "python AI_Employee_Vault/scripts/twitter_poster.py",
        expected_strings=["Tweet", "posted"]
    )

def test_gold_tier_orchestrator():
    """Test Gold Tier Orchestrator"""
    print_header("STEP 7: TESTING GOLD TIER ORCHESTRATOR")
    
    script_path = Path("AI_Employee_Vault/scripts/gold_tier_orchestrator.py")
    if not script_path.exists():
        print_error("gold_tier_orchestrator.py not found!")
        test_results['failed'].append("Gold Tier Orchestrator: Script missing")
        return False
    
    return run_test(
        "Gold Tier Orchestrator",
        "python AI_Employee_Vault/scripts/gold_tier_orchestrator.py --check",
        expected_strings=["Gold Tier", "Status"]
    )

def check_action_files():
    """Check if action files were created"""
    print_header("STEP 8: CHECKING ACTION FILES")
    
    needs_action_path = Path("AI_Employee_Vault/Needs_Action")
    
    if not needs_action_path.exists():
        print_error("Needs_Action folder not found!")
        return False
    
    # Count files in each subfolder
    subfolders = ['email', 'social', 'whatsapp', 'files']
    total_files = 0
    
    for subfolder in subfolders:
        folder_path = needs_action_path / subfolder
        if folder_path.exists():
            files = list(folder_path.glob("*.md"))
            count = len(files)
            total_files += count
            if count > 0:
                print_success(f"{subfolder}/: {count} action files")
            else:
                print_info(f"{subfolder}/: 0 action files")
    
    if total_files > 0:
        print_success(f"Total action files: {total_files}")
        test_results['passed'].append("Action Files Created")
    else:
        print_warning("No action files found (may need to run watchers first)")
        test_results['warnings'].append("No action files found")
    
    return True

def check_logs():
    """Check if audit logs exist"""
    print_header("STEP 9: CHECKING AUDIT LOGS")
    
    logs_path = Path("AI_Employee_Vault/Logs")
    
    if not logs_path.exists():
        print_error("Logs folder not found!")
        test_results['failed'].append("Audit Logs: Folder missing")
        return False
    
    log_files = list(logs_path.glob("*.json"))
    
    if log_files:
        print_success(f"Found {len(log_files)} log files")
        
        # Show latest log
        latest = max(log_files, key=lambda f: f.stat().st_mtime)
        print_info(f"Latest: {latest.name}")
        
        test_results['passed'].append("Audit Logs Check")
        return True
    else:
        print_warning("No log files found (will be created on first action)")
        test_results['warnings'].append("No log files found")
        return True

def print_summary():
    """Print test summary"""
    print_header("TEST SUMMARY")
    
    total = len(test_results['passed']) + len(test_results['failed'])
    passed = len(test_results['passed'])
    failed = len(test_results['failed'])
    warnings = len(test_results['warnings'])
    
    print(f"{Colors.BOLD}Total Tests: {total}{Colors.RESET}")
    print(f"{Colors.GREEN}Passed: {passed}{Colors.RESET}")
    print(f"{Colors.RED}Failed: {failed}{Colors.RESET}")
    print(f"{Colors.YELLOW}Warnings: {warnings}{Colors.RESET}")
    
    print()
    
    if test_results['passed']:
        print_subheader("✅ PASSED TESTS")
        for test in test_results['passed']:
            print(f"  {Colors.GREEN}✅{Colors.RESET} {test}")
    
    if test_results['failed']:
        print_subheader("❌ FAILED TESTS")
        for test in test_results['failed']:
            print(f"  {Colors.RED}❌{Colors.RESET} {test}")
    
    if test_results['warnings']:
        print_subheader("⚠️  WARNINGS")
        for test in test_results['warnings']:
            print(f"  {Colors.YELLOW}⚠️{Colors.RESET} {test}")
    
    print()
    
    # Calculate percentage
    if total > 0:
        percentage = (passed / total) * 100
        print(f"{Colors.BOLD}Success Rate: {percentage:.1f}%{Colors.RESET}")
        
        if percentage >= 90:
            print(f"\n{Colors.GREEN}{Colors.BOLD}🏆 GOLD TIER READY FOR DEMO!{Colors.RESET}")
            print(f"\n{Colors.INFO}Your AI Employee is {percentage:.0f}% ready for the hackathon demo!{Colors.RESET}")
        elif percentage >= 70:
            print(f"\n{Colors.YELLOW}{Colors.BOLD}⚠️  MOSTLY READY - Fix {failed} issues{Colors.RESET}")
        else:
            print(f"\n{Colors.RED}{Colors.BOLD}❌ NEEDS WORK - {failed} issues to fix{Colors.RESET}")
    
    print()

def main():
    """Main test runner"""
    print_header("🏆 GOLD TIER DEMO - COMPLETE FEATURE TEST")
    print(f"{Colors.INFO}Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{Colors.RESET}")
    print(f"{Colors.INFO}Working Directory: {Path.cwd()}{Colors.RESET}")
    
    # Change to project root
    project_root = Path(__file__).parent.parent.parent
    os.chdir(project_root)
    print_info(f"Project Root: {project_root}\n")
    
    # Run all tests
    check_credentials()
    check_vault_structure()
    
    # Ask user which tests to run
    print_header("SELECT TESTS TO RUN")
    print("1. Run ALL integration tests")
    print("2. Run only Facebook test")
    print("3. Run only LinkedIn test")
    print("4. Run only Twitter test")
    print("5. Run only Gmail test")
    print("6. Skip integration tests (credentials may be invalid)")
    print()
    
    choice = input("Enter choice (1-6): ").strip()
    
    if choice == '1':
        test_facebook_integration()
        test_gmail_integration()
        test_linkedin_integration()
        test_twitter_integration()
    elif choice == '2':
        test_facebook_integration()
    elif choice == '3':
        test_linkedin_integration()
    elif choice == '4':
        test_twitter_integration()
    elif choice == '5':
        test_gmail_integration()
    # else skip integration tests
    
    check_action_files()
    check_logs()
    
    # Print summary
    print_summary()
    
    # Save results
    results_file = Path("AI_Employee_Vault/TEST_RESULTS.json")
    with open(results_file, 'w') as f:
        json.dump({
            'timestamp': datetime.now().isoformat(),
            'passed': test_results['passed'],
            'failed': test_results['failed'],
            'warnings': test_results['warnings'],
            'success_rate': len(test_results['passed']) / (len(test_results['passed']) + len(test_results['failed'])) * 100 if (len(test_results['passed']) + len(test_results['failed'])) > 0 else 0
        }, f, indent=2)
    
    print_info(f"Test results saved to: {results_file}")
    print()
    
    return 0 if not test_results['failed'] else 1

if __name__ == "__main__":
    sys.exit(main())
