"""
Test Script for AI Employee Bronze Tier

This script tests all components of the Bronze Tier setup:
1. File System Watcher
2. Orchestrator
3. Folder structure
4. File creation/reading

Run this script to verify everything is working correctly.
"""

import sys
from pathlib import Path
import time
import json

# Colors for output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_header(text):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text:^60}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.RESET}\n")

def print_success(text):
    print(f"[PASS] {text}")

def print_error(text):
    print(f"[FAIL] {text}")

def print_info(text):
    print(f"[INFO] {text}")

def test_folder_structure(vault_path):
    """Test 1: Verify all required folders exist"""
    print_header("TEST 1: Folder Structure")
    
    required_folders = [
        'Inbox',
        'Needs_Action',
        'Done',
        'Plans',
        'Pending_Approval',
        'Approved',
        'Rejected',
        'Logs',
        'Invoices',
        'Accounting',
        'Briefings',
        'Templates',
        'scripts',
        'skills'
    ]
    
    passed = 0
    failed = 0
    
    for folder in required_folders:
        folder_path = vault_path / folder
        if folder_path.exists() and folder_path.is_dir():
            print_success(f"Folder exists: {folder}/")
            passed += 1
        else:
            print_error(f"Folder missing: {folder}/")
            failed += 1
    
    print(f"\n{Colors.BOLD}Result: {passed}/{len(required_folders)} folders found{Colors.RESET}")
    return failed == 0

def test_required_files(vault_path):
    """Test 2: Verify all required files exist"""
    print_header("TEST 2: Required Files")
    
    required_files = [
        'Dashboard.md',
        'Company_Handbook.md',
        'Business_Goals.md',
        'README.md',
        'scripts/filesystem_watcher.py',
        'scripts/orchestrator.py',
        'skills/SKILL.md',
        'Accounting/Current_Month.md',
        'Accounting/Rates.md',
        'Templates/Invoice_Template.md',
        'Templates/Plan_Template.md'
    ]
    
    passed = 0
    failed = 0
    
    for file in required_files:
        file_path = vault_path / file
        if file_path.exists() and file_path.is_file():
            print_success(f"File exists: {file}")
            passed += 1
        else:
            print_error(f"File missing: {file}")
            failed += 1
    
    print(f"\n{Colors.BOLD}Result: {passed}/{len(required_files)} files found{Colors.RESET}")
    return failed == 0

def test_python_syntax(vault_path):
    """Test 3: Verify Python scripts have valid syntax"""
    print_header("TEST 3: Python Script Syntax")
    
    scripts = [
        'scripts/filesystem_watcher.py',
        'scripts/orchestrator.py'
    ]
    
    passed = 0
    failed = 0
    
    for script in scripts:
        script_path = vault_path / script
        try:
            with open(script_path, 'r', encoding='utf-8') as f:
                compile(f.read(), script_path, 'exec')
            print_success(f"Syntax OK: {script}")
            passed += 1
        except SyntaxError as e:
            print_error(f"Syntax Error in {script}: {e}")
            failed += 1
        except Exception as e:
            print_error(f"Error reading {script}: {e}")
            failed += 1
    
    print(f"\n{Colors.BOLD}Result: {passed}/{len(scripts)} scripts valid{Colors.RESET}")
    return failed == 0

def test_file_read_write(vault_path):
    """Test 4: Test file read/write operations"""
    print_header("TEST 4: File Read/Write Operations")
    
    test_file = vault_path / 'Inbox' / 'test_read_write.txt'
    test_content = "Test content for Bronze Tier validation"
    
    try:
        # Write test file
        test_file.write_text(test_content, encoding='utf-8')
        print_success("Successfully wrote test file to Inbox/")
        
        # Read test file
        read_content = test_file.read_text(encoding='utf-8')
        if read_content == test_content:
            print_success("Successfully read test file - content matches")
        else:
            print_error("Content mismatch when reading test file")
            return False
        
        # Clean up - move to Needs_Action (simulate watcher)
        needs_action_file = vault_path / 'Needs_Action' / 'test_read_write.txt'
        test_file.rename(needs_action_file)
        print_success("Successfully moved file to Needs_Action/")
        
        # Clean up - delete test file
        needs_action_file.unlink()
        print_success("Test file cleaned up successfully")
        
        print_success("All read/write operations working")
        return True
        
    except Exception as e:
        print_error(f"Read/Write test failed: {e}")
        return False

def test_watcher_simulation(vault_path):
    """Test 5: Simulate watcher operation"""
    print_header("TEST 5: Watcher Simulation")
    
    # Create a test file in Inbox
    test_file = vault_path / 'Inbox' / 'watcher_test.txt'
    test_content = "This is a watcher test file"
    
    try:
        # Create test file
        test_file.write_text(test_content, encoding='utf-8')
        print_success("Created test file in Inbox/")
        
        # Verify file exists
        if test_file.exists():
            print_success("Test file verified in Inbox/")
        else:
            print_error("Test file not found in Inbox/")
            return False
        
        print_info("To test the actual watcher, run:")
        print_info("  cd scripts")
        print_info("  python filesystem_watcher.py ..")
        print_info("Then drop a file in Inbox/ and watch it move to Needs_Action/")
        
        # Clean up
        test_file.unlink()
        print_success("Test file cleaned up")
        
        return True
        
    except Exception as e:
        print_error(f"Watcher simulation failed: {e}")
        return False

def test_orchestrator_import(vault_path):
    """Test 6: Test orchestrator can be imported"""
    print_header("TEST 6: Orchestrator Import Test")
    
    try:
        # Add scripts folder to path
        scripts_path = vault_path / 'scripts'
        sys.path.insert(0, str(scripts_path))
        
        # Try to import orchestrator
        import orchestrator
        print_success("Orchestrator module imported successfully")
        
        # Try to create Orchestrator instance
        orchestrator_instance = orchestrator.Orchestrator(str(vault_path))
        print_success("Orchestrator instance created successfully")
        
        # Test get_pending_items
        pending = orchestrator_instance.get_pending_items()
        print_success(f"Orchestrator can scan Needs_Action/ (found {len(pending)} items)")
        
        return True
        
    except ImportError as e:
        print_error(f"Failed to import orchestrator: {e}")
        return False
    except Exception as e:
        print_error(f"Orchestrator test failed: {e}")
        return False
    finally:
        # Clean up sys.path
        if str(scripts_path) in sys.path:
            sys.path.remove(str(scripts_path))

def test_markdown_content(vault_path):
    """Test 7: Verify Markdown files have valid content"""
    print_header("TEST 7: Markdown Content Validation")
    
    files_to_check = {
        'Dashboard.md': ['Dashboard', 'Quick Stats'],
        'Company_Handbook.md': ['Company Handbook', 'Rules'],
        'Business_Goals.md': ['Business Goals', 'Revenue']
    }
    
    passed = 0
    failed = 0
    
    for file, keywords in files_to_check.items():
        file_path = vault_path / file
        try:
            content = file_path.read_text(encoding='utf-8')
            
            # Check for keywords
            found_keywords = [kw for kw in keywords if kw.lower() in content.lower()]
            
            if len(found_keywords) == len(keywords):
                print_success(f"{file}: Contains expected content")
                passed += 1
            else:
                missing = set(keywords) - set(found_keywords)
                print_error(f"{file}: Missing content related to: {missing}")
                failed += 1
                
        except Exception as e:
            print_error(f"Error reading {file}: {e}")
            failed += 1
    
    print(f"\n{Colors.BOLD}Result: {passed}/{len(files_to_check)} files validated{Colors.RESET}")
    return failed == 0

def run_all_tests(vault_path):
    """Run all tests and provide summary"""
    print_header("AI EMPLOYEE BRONZE TIER - TEST SUITE")
    print_info(f"Testing vault at: {vault_path}")
    
    results = []
    
    # Run all tests
    results.append(("Folder Structure", test_folder_structure(vault_path)))
    results.append(("Required Files", test_required_files(vault_path)))
    results.append(("Python Syntax", test_python_syntax(vault_path)))
    results.append(("File Read/Write", test_file_read_write(vault_path)))
    results.append(("Watcher Simulation", test_watcher_simulation(vault_path)))
    results.append(("Orchestrator Import", test_orchestrator_import(vault_path)))
    results.append(("Markdown Content", test_markdown_content(vault_path)))
    
    # Summary
    print_header("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        if result:
            print_success(f"{test_name}: PASSED")
        else:
            print_error(f"{test_name}: FAILED")
    
    print(f"\n{Colors.BOLD}{'='*60}{Colors.RESET}")
    print(f"{Colors.BOLD}Overall: {passed}/{total} tests passed{Colors.RESET}")
    print(f"{Colors.BOLD}{'='*60}{Colors.RESET}")
    
    if passed == total:
        print(f"\n[SUCCESS] ALL TESTS PASSED! Bronze Tier is ready!\n")
        print("Next steps:")
        print("1. Open vault in Obsidian")
        print("2. Run: cd scripts && python filesystem_watcher.py ..")
        print("3. Drop a file in Inbox/")
        print("4. Run: python orchestrator.py ..")
        print("5. Trigger Claude Code manually")
        return True
    else:
        print(f"\n[WARNING] SOME TESTS FAILED! Please fix issues above.\n")
        return False

def main():
    """Main entry point"""
    print(f"\n{Colors.BOLD}AI Employee Bronze Tier - Test Suite{Colors.RESET}")
    print("="*60)
    
    # Get vault path from command line or use current directory
    if len(sys.argv) > 1:
        vault_path = Path(sys.argv[1])
    else:
        vault_path = Path.cwd()
    
    if not vault_path.exists():
        print_error(f"Vault path does not exist: {vault_path}")
        sys.exit(1)
    
    # Run all tests
    success = run_all_tests(vault_path)
    
    # Exit with appropriate code
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
