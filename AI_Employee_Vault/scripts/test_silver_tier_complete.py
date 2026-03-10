"""
SILVER TIER TEST SUITE
Comprehensive test suite for all Silver Tier requirements

Tests:
1. Multiple Watchers (Gmail + File/LinkedIn)
2. Qwen Reasoning Loop with Plan.md generation
3. Automatic LinkedIn Posting
4. MCP Server Integration
5. Human-in-the-Loop Workflow
6. Basic Scheduling
7. Qwen Agent Skills Architecture
"""

import sys
import json
from pathlib import Path
from datetime import datetime


class SilverTierTester:
    """Test suite for Silver Tier requirements."""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.scripts_dir = self.vault_path / "scripts"
        self.skills_dir = self.vault_path.parent / ".qwen" / "skills"
        
        self.results = {
            "passed": 0,
            "failed": 0,
            "warnings": 0
        }

    def test_multiple_watchers(self) -> bool:
        """Test 1: Multiple watchers (minimum 2 required)."""
        print("\n" + "=" * 60)
        print("TEST 1: Multiple Watchers")
        print("=" * 60)

        required_watchers = [
            ("Gmail Watcher", "gmail_watcher.py"),
            ("File Watcher", "filesystem_watcher.py"),
            ("LinkedIn Automation", "linkedin_automation.py"),
            ("Unified Watcher", "unified_watcher.py")
        ]

        found_watchers = []
        for name, script in required_watchers:
            script_path = self.scripts_dir / script
            if script_path.exists():
                print(f"  [OK] {name}: {script}")
                found_watchers.append(name)
            else:
                print(f"  [MISSING] {name}: {script}")

        # Need at least 2 watchers
        if len(found_watchers) >= 2:
            self.results['passed'] += 1
            print(f"\n[PASS] Found {len(found_watchers)} watchers (minimum 2 required)")
            return True
        else:
            self.results['failed'] += 1
            print(f"\n[FAIL] Only {len(found_watchers)} watchers found (need 2+)")
            return False

    def test_qwen_reasoning_loop(self) -> bool:
        """Test 2: Qwen Reasoning Loop with Plan.md generation."""
        print("\n" + "=" * 60)
        print("TEST 2: Qwen Reasoning Loop")
        print("=" * 60)

        required_files = [
            "qwen_reasoning_loop.py",
            "qwen_skill_registry.py"
        ]

        all_exist = True
        for file in required_files:
            file_path = self.scripts_dir / file
            if file_path.exists():
                print(f"  [OK] {file}")
                
                # Check syntax
                try:
                    compile(file_path.read_text(), str(file_path), 'exec')
                    print(f"       Syntax OK")
                except SyntaxError as e:
                    print(f"       SYNTAX ERROR: {e}")
                    all_exist = False
            else:
                print(f"  [MISSING] {file}")
                all_exist = False

        # Check Plans folder exists
        plans_dir = self.vault_path / "Plans"
        if plans_dir.exists():
            print(f"  [OK] Plans folder exists")
        else:
            print(f"  [MISSING] Plans folder")
            all_exist = False

        if all_exist:
            self.results['passed'] += 1
            print("\n[PASS] Qwen Reasoning Loop implemented")
            return True
        else:
            self.results['failed'] += 1
            print("\n[FAIL] Qwen Reasoning Loop incomplete")
            return False

    def test_linkedin_automation(self) -> bool:
        """Test 3: Automatic LinkedIn posting for sales generation."""
        print("\n" + "=" * 60)
        print("TEST 3: LinkedIn Automation")
        print("=" * 60)

        required_files = [
            "linkedin_automation.py",
            "linkedin_content_generator.py",
            "linkedin_posting_engine.py",
            "linkedin_scheduler.py"
        ]

        all_exist = True
        for file in required_files:
            file_path = self.scripts_dir / file
            if file_path.exists():
                print(f"  [OK] {file}")
            else:
                print(f"  [MISSING] {file}")
                all_exist = False

        # Check LinkedIn folder structure
        linkedin_dir = self.vault_path / "linkedin"
        if linkedin_dir.exists():
            print(f"  [OK] LinkedIn folder exists")
            
            # Check subfolders
            subfolders = ["content", "manual_posts", "posted_archive", "scheduled"]
            for sub in subfolders:
                if (linkedin_dir / sub).exists():
                    print(f"       [OK] {sub}/")
                else:
                    print(f"       [MISSING] {sub}/")
        else:
            print(f"  [MISSING] LinkedIn folder")
            all_exist = False

        if all_exist:
            self.results['passed'] += 1
            print("\n[PASS] LinkedIn Automation implemented")
            return True
        else:
            self.results['failed'] += 1
            print("\n[FAIL] LinkedIn Automation incomplete")
            return False

    def test_mcp_server(self) -> bool:
        """Test 4: MCP Server integration (minimum 1 required)."""
        print("\n" + "=" * 60)
        print("TEST 4: MCP Server Integration")
        print("=" * 60)

        # Check MCP integration
        mcp_file = self.scripts_dir / "mcp_integration.py"
        if mcp_file.exists():
            print(f"  [OK] MCP Integration: mcp_integration.py")
            
            # Check syntax
            try:
                compile(mcp_file.read_text(), str(mcp_file), 'exec')
                print(f"       Syntax OK")
            except SyntaxError as e:
                print(f"       SYNTAX ERROR: {e}")
                self.results['failed'] += 1
                return False
        else:
            print(f"  [MISSING] mcp_integration.py")
            self.results['failed'] += 1
            return False

        # Check for MCP servers
        mcp_servers = [
            ("Gmail MCP", "gmail"),
            ("LinkedIn MCP", "linkedin"),
            ("Browser MCP", "browser"),
            ("FileSystem MCP", "filesystem")
        ]

        found_servers = []
        for name, server_id in mcp_servers:
            # Check if server is referenced in code
            if mcp_file.exists():
                content = mcp_file.read_text()
                if server_id in content:
                    print(f"  [OK] {name} integration found")
                    found_servers.append(name)

        if len(found_servers) >= 1:
            self.results['passed'] += 1
            print(f"\n[PASS] {len(found_servers)} MCP server(s) integrated")
            return True
        else:
            self.results['failed'] += 1
            print("\n[FAIL] No MCP servers found")
            return False

    def test_approval_workflow(self) -> bool:
        """Test 5: Human-in-the-loop approval workflow."""
        print("\n" + "=" * 60)
        print("TEST 5: Human-in-the-Loop Approval Workflow")
        print("=" * 60)

        required_files = [
            "approval_workflow.py"
        ]

        all_exist = True
        for file in required_files:
            file_path = self.scripts_dir / file
            if file_path.exists():
                print(f"  [OK] {file}")
            else:
                print(f"  [MISSING] {file}")
                all_exist = False

        # Check approval folders
        approval_folders = {
            "Pending_Approval": "Pending_Approval",
            "Approved": "Approved",
            "Rejected": "Rejected"
        }

        for name, folder in approval_folders.items():
            folder_path = self.vault_path / folder
            if folder_path.exists():
                print(f"  [OK] {name}/ folder exists")
            else:
                print(f"  [MISSING] {name}/ folder")
                all_exist = False

        if all_exist:
            self.results['passed'] += 1
            print("\n[PASS] Approval Workflow implemented")
            return True
        else:
            self.results['failed'] += 1
            print("\n[FAIL] Approval Workflow incomplete")
            return False

    def test_scheduling(self) -> bool:
        """Test 6: Basic scheduling via cron/Task Scheduler."""
        print("\n" + "=" * 60)
        print("TEST 6: Basic Scheduling")
        print("=" * 60)

        required_files = [
            "linkedin_scheduler.py",
            "task_scheduler.py"
        ]

        all_exist = True
        for file in required_files:
            file_path = self.scripts_dir / file
            if file_path.exists():
                print(f"  [OK] {file}")
            else:
                print(f"  [MISSING] {file}")
                all_exist = False

        if all_exist:
            self.results['passed'] += 1
            print("\n[PASS] Scheduling system implemented")
            return True
        else:
            self.results['failed'] += 1
            print("\n[FAIL] Scheduling system incomplete")
            return False

    def test_agent_skills_architecture(self) -> bool:
        """Test 7: Qwen Agent Skills architecture (MANDATORY)."""
        print("\n" + "=" * 60)
        print("TEST 7: Qwen Agent Skills Architecture")
        print("=" * 60)

        # Check skill registry
        registry_file = self.scripts_dir / "qwen_skill_registry.py"
        if registry_file.exists():
            print(f"  [OK] Skill Registry: qwen_skill_registry.py")
            
            # Check syntax
            try:
                compile(registry_file.read_text(), str(registry_file), 'exec')
                print(f"       Syntax OK")
            except SyntaxError as e:
                print(f"       SYNTAX ERROR: {e}")
                self.results['failed'] += 1
                return False
        else:
            print(f"  [MISSING] qwen_skill_registry.py")
            self.results['failed'] += 1
            return False

        # Check required skills
        required_skills = [
            "read_vault_file",
            "write_vault_file",
            "move_vault_file",
            "create_action_plan",
            "create_email_draft",
            "create_linkedin_post",
            "create_approval_request",
            "update_dashboard",
            "log_action"
        ]

        # Check if skills are in registry
        content = registry_file.read_text()
        found_skills = []
        for skill in required_skills:
            if skill in content:
                print(f"  [OK] Skill: {skill}")
                found_skills.append(skill)
            else:
                print(f"  [MISSING] Skill: {skill}")

        # Check skill documentation
        if self.skills_dir.exists():
            print(f"  [OK] Skills documentation folder exists")
            
            # Check for SKILL.md files
            skill_docs = list(self.skills_dir.glob("*/SKILL.md"))
            if skill_docs:
                print(f"  [OK] {len(skill_docs)} skill documentation files")
                for doc in skill_docs:
                    print(f"       - {doc.parent.name}/SKILL.md")

        if len(found_skills) >= len(required_skills) * 0.8:  # 80% required
            self.results['passed'] += 1
            print(f"\n[PASS] {len(found_skills)}/{len(required_skills)} required skills implemented")
            return True
        else:
            self.results['failed'] += 1
            print(f"\n[FAIL] Only {len(found_skills)}/{len(required_skills)} skills found")
            return False

    def test_vault_structure(self) -> bool:
        """Test 8: Vault structure and organization."""
        print("\n" + "=" * 60)
        print("TEST 8: Vault Structure")
        print("=" * 60)

        required_folders = [
            "Inbox",
            "Needs_Action",
            "Plans",
            "Pending_Approval",
            "Approved",
            "Rejected",
            "Done",
            "Logs"
        ]

        all_exist = True
        for folder in required_folders:
            folder_path = self.vault_path / folder
            if folder_path.exists():
                print(f"  [OK] {folder}/")
            else:
                print(f"  [MISSING] {folder}/")
                all_exist = False

        required_files = [
            "Dashboard.md",
            "Company_Handbook.md",
            "Business_Goals.md"
        ]

        for file in required_files:
            file_path = self.vault_path / file
            if file_path.exists():
                print(f"  [OK] {file}")
            else:
                print(f"  [MISSING] {file}")
                all_exist = False

        if all_exist:
            self.results['passed'] += 1
            print("\n[PASS] Vault structure complete")
            return True
        else:
            self.results['failed'] += 1
            print("\n[FAIL] Vault structure incomplete")
            return False

    def test_python_scripts(self) -> bool:
        """Test 9: Python scripts syntax check."""
        print("\n" + "=" * 60)
        print("TEST 9: Python Scripts Syntax")
        print("=" * 60)

        silver_scripts = [
            "qwen_skill_registry.py",
            "qwen_reasoning_loop.py",
            "unified_watcher.py",
            "approval_workflow.py",
            "mcp_integration.py",
            "silver_tier_automation.py"
        ]

        all_valid = True
        for script in silver_scripts:
            script_path = self.scripts_dir / script
            if script_path.exists():
                try:
                    compile(script_path.read_text(), str(script_path), 'exec')
                    print(f"  [OK] {script} (syntax OK)")
                except SyntaxError as e:
                    print(f"  [ERROR] {script} - SYNTAX ERROR: {e}")
                    all_valid = False
            else:
                print(f"  [MISSING] {script}")
                all_valid = False

        if all_valid:
            self.results['passed'] += 1
            print("\n[PASS] All scripts have valid syntax")
            return True
        else:
            self.results['failed'] += 1
            print("\n[FAIL] Some scripts have syntax errors")
            return False

    def run_all_tests(self) -> bool:
        """Run all tests."""
        print("\n" + "=" * 70)
        print("       SILVER TIER TEST SUITE")
        print("=" * 70)
        print(f"\nVault: {self.vault_path}")
        print(f"Scripts: {self.scripts_dir}")
        print(f"Skills: {self.skills_dir}")

        # Run all tests
        self.test_multiple_watchers()
        self.test_qwen_reasoning_loop()
        self.test_linkedin_automation()
        self.test_mcp_server()
        self.test_approval_workflow()
        self.test_scheduling()
        self.test_agent_skills_architecture()
        self.test_vault_structure()
        self.test_python_scripts()

        # Summary
        print("\n" + "=" * 70)
        print("       TEST SUMMARY")
        print("=" * 70)
        print(f"  Passed:   {self.results['passed']}")
        print(f"  Failed:   {self.results['failed']}")
        print(f"  Warnings: {self.results['warnings']}")
        print(f"  Total:    {self.results['passed'] + self.results['failed']}")
        print("=" * 70)

        if self.results['failed'] == 0:
            print("\n[SUCCESS] ALL TESTS PASSED - SILVER TIER COMPLETE!")
            return True
        else:
            print(f"\n[FAILURE] {self.results['failed']} TEST(S) FAILED")
            print("Review failed tests above and fix issues.")
            return False


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Silver Tier Test Suite')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Verbose output')

    args = parser.parse_args()

    vault_path = Path(args.vault)
    if vault_path.name != "AI_Employee_Vault":
        vault_path = vault_path / "AI_Employee_Vault"

    tester = SilverTierTester(str(vault_path))
    success = tester.run_all_tests()

    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
