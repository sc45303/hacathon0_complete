"""
HUMAN-IN-THE-LOOP APPROVAL WORKFLOW
Manages approval requests for sensitive actions

Flow:
1. Qwen creates draft in /Pending_Approval/
2. Human reviews and moves to /Approved/
3. System executes via MCP
4. Logs result and moves to /Done/
"""

import json
import sys
import time
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional

from qwen_skill_registry import create_skill_registry


class ApprovalWorkflowManager:
    """
    Manages human-in-the-loop approval workflow.
    
    Monitors /Pending_Approval/ and /Approved/ folders,
    executes approved actions via MCP, and logs results.
    """

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.registry = create_skill_registry(vault_path)
        
        self.pending_dir = self.vault_path / "Pending_Approval"
        self.approved_dir = self.vault_path / "Approved"
        self.done_dir = self.vault_path / "Done" / "approvals"
        
        # Ensure directories exist
        for dir_path in [self.pending_dir, self.approved_dir, self.done_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)

    def run_cycle(self) -> Dict[str, Any]:
        """
        Run one approval workflow cycle.
        
        Returns:
            {
                "approved_processed": int,
                "rejected_archived": int
            }
        """
        results = {
            "approved_processed": 0,
            "rejected_archived": 0
        }

        # Check Approved folder for actions to execute
        approved_files = self._get_approved_files()
        
        for approved_file in approved_files:
            try:
                # Process the approved action
                success = self._process_approved_file(approved_file)
                
                if success:
                    results["approved_processed"] += 1
                    
            except Exception as e:
                self.registry.log_action("approval_processing_error", {
                    "file": str(approved_file.name),
                    "error": str(e)
                })

        # Check Rejected folder for archiving
        rejected_files = self._get_rejected_files()
        
        for rejected_file in rejected_files:
            try:
                self._archive_rejected_file(rejected_file)
                results["rejected_archived"] += 1
            except:
                pass

        return results

    def _get_approved_files(self) -> List[Path]:
        """Get files from Approved folder."""
        if not self.approved_dir.exists():
            return []
        
        return list(self.approved_dir.glob("*.md"))

    def _get_rejected_files(self) -> List[Path]:
        """Get files from Rejected folder."""
        rejected_dir = self.vault_path / "Rejected"
        if not rejected_dir.exists():
            return []
        
        return list(rejected_dir.glob("*.md"))

    def _process_approved_file(self, approved_file: Path) -> bool:
        """
        Process an approved file.
        
        1. Read the file to determine action type
        2. Execute via MCP
        3. Log result
        4. Move to Done
        """
        # Read file content
        content_result = self.registry.read_vault_file(
            str(approved_file.relative_to(self.vault_path))
        )
        
        if not content_result.get("success"):
            return False
        
        content = content_result.get("content", "")
        
        # Parse frontmatter to get type
        action_type = self._parse_action_type(content)
        
        if not action_type:
            self.registry.log_action("unknown_action_type", {
                "file": str(approved_file.name)
            })
            return False
        
        # Execute based on action type
        print(f"[APPROVED] Executing {action_type} from {approved_file.name}")
        
        if action_type == "email_draft":
            success = self._execute_email_send(approved_file, content)
        elif action_type == "linkedin_post_draft":
            success = self._execute_linkedin_post(approved_file, content)
        elif action_type == "approval_request":
            success = self._execute_approval_action(approved_file, content)
        else:
            success = self._execute_generic_action(approved_file, content)
        
        if success:
            # Move to Done
            self.registry.move_vault_file(
                str(approved_file.relative_to(self.vault_path)),
                str(f"Done/approvals/{approved_file.name}")
            )
            
            self.registry.log_action("approved_action_completed", {
                "file": str(approved_file.name),
                "type": action_type
            })
            
            # Update dashboard
            self.registry.update_dashboard(
                section="Recent Activity",
                content=f"Executed approved {action_type}",
                operation="append"
            )
        
        return success

    def _parse_action_type(self, content: str) -> Optional[str]:
        """Parse action type from file content."""
        # Look for type in frontmatter
        if "type: email_draft" in content:
            return "email_draft"
        elif "type: linkedin_post_draft" in content:
            return "linkedin_post_draft"
        elif "type: linkedin_manual" in content:
            # Treat manual LinkedIn posts as post drafts
            return "linkedin_post_draft"
        elif "type: approval_request" in content:
            return "approval_request"
        elif "type: email" in content:
            return "email"
        elif "type: social_media" in content:
            return "social_media"
        return None

    def _execute_email_send(self, approved_file: Path, content: str) -> bool:
        """Execute email sending via MCP."""
        # Parse email details from content - read from frontmatter
        to = self._parse_field(content, "to:")
        subject = self._parse_field(content, "subject:")
        
        # If still pending_extraction, extract from the task content
        if not to or to == "pending_extraction":
            # Look for the original task content in the file
            if "To:" in content:
                for line in content.split('\n'):
                    if line.strip().startswith('To:') and 'pending_extraction' not in line:
                        to = line.split(':', 1)[1].strip()
                        break
        
        if not subject or subject == "pending_extraction":
            if "Subject:" in content:
                for line in content.split('\n'):
                    if line.strip().startswith('Subject:') and 'pending_extraction' not in line:
                        subject = line.split(':', 1)[1].strip()
                        break
        
        # Extract body (between ## Message Body and next section)
        body_start = content.find("## Message Body")
        if body_start == -1:
            # Try alternative: between ## Message and ---
            body_start = content.find("## Message\n")
        
        if body_start == -1:
            body = content
        else:
            body_start += content[body_start:].find('\n') + 1
            body_end = content.find("---", body_start)
            if body_end == -1:
                body_end = len(content)
            body = content[body_start:body_end].strip()

        # Call MCP to send email - use Approved/ folder path
        result = self.registry.send_email_via_mcp(f"Approved/{approved_file.name}")

        if result.get("success"):
            print(f"[EMAIL] Sent to {to}: {subject}")
            return True
        else:
            print(f"[EMAIL] Failed: {result.get('error', 'Unknown error')}")
            return False

    def _execute_linkedin_post(self, approved_file: Path, content: str) -> bool:
        """Execute LinkedIn posting via MCP."""
        # Call MCP to post to LinkedIn - use Approved/ folder path
        result = self.registry.post_to_linkedin_via_mcp(f"Approved/{approved_file.name}")

        if result.get("success"):
            post_url = result.get("post_url", "unknown")
            print(f"[LINKEDIN] Posted: {post_url}")
            return True
        else:
            print(f"[LINKEDIN] Failed: {result.get('error', 'Unknown error')}")
            return False

    def _execute_approval_action(self, approved_file: Path, content: str) -> bool:
        """Execute generic approval action."""
        # Parse action type from approval request
        action_type = self._parse_field(content, "action_type:")
        
        if action_type:
            result = self.registry.process_approved_action(
                approved_file.stem,
                action_type
            )
            return result.get("success", False)
        
        return True

    def _execute_generic_action(self, approved_file: Path, content: str) -> bool:
        """Execute generic approved action."""
        # For generic actions, just log and archive
        self.registry.log_action("generic_action_approved", {
            "file": str(approved_file.name)
        })
        return True

    def _archive_rejected_file(self, rejected_file: Path):
        """Archive a rejected file."""
        # Move to Done/rejected
        self.registry.move_vault_file(
            str(rejected_file.relative_to(self.vault_path)),
            str(f"Done/rejected/{rejected_file.name}")
        )
        
        self.registry.log_action("rejected_action_archived", {
            "file": str(rejected_file.name)
        })

    def _parse_field(self, content: str, field: str) -> str:
        """Parse a field from frontmatter."""
        for line in content.split("\n"):
            if line.startswith(field):
                return line.replace(field, "").strip()
        return ""

    def create_approval_request(self, action_type: str, details: Dict,
                                reason: str = "") -> Dict[str, Any]:
        """
        Create a new approval request.
        
        This is a convenience method that uses the registry skill.
        """
        return self.registry.create_approval_request(action_type, details, reason)


def run_approval_workflow(vault_path: str, continuous: bool = False,
                          interval_seconds: int = 60):
    """
    Run the approval workflow manager.
    
    Args:
        vault_path: Path to vault folder
        continuous: Run continuously or once
        interval_seconds: Check interval for continuous mode
    """
    manager = ApprovalWorkflowManager(vault_path)
    
    print("=" * 60)
    print("HUMAN-IN-THE-LOOP APPROVAL WORKFLOW")
    print("=" * 60)
    print(f"Vault: {vault_path}")
    print(f"Mode: {'Continuous' if continuous else 'Single cycle'}")
    
    if continuous:
        print(f"Checking every {interval_seconds} seconds...")
        print("\nPress Ctrl+C to stop...\n")
        
        try:
            while True:
                results = manager.run_cycle()
                
                if results["approved_processed"] > 0:
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] "
                          f"Processed {results['approved_processed']} approved actions, "
                          f"archived {results['rejected_archived']} rejected")
                
                time.sleep(interval_seconds)
                
        except KeyboardInterrupt:
            print("\n\nStopping approval workflow...")
    else:
        results = manager.run_cycle()
        
        print(f"\nCycle Complete:")
        print(f"  - Approved processed: {results['approved_processed']}")
        print(f"  - Rejected archived: {results['rejected_archived']}")


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Approval Workflow Manager")
    parser.add_argument("--vault", default="..", help="Vault path")
    parser.add_argument("--continuous", action="store_true",
                       help="Run continuously")
    parser.add_argument("--interval", type=int, default=60,
                       help="Check interval in seconds")
    
    args = parser.parse_args()
    
    vault_path = Path(args.vault)
    if vault_path.name != "AI_Employee_Vault":
        vault_path = vault_path / "AI_Employee_Vault"
    
    run_approval_workflow(
        str(vault_path),
        continuous=args.continuous,
        interval_seconds=args.interval
    )


if __name__ == "__main__":
    main()
