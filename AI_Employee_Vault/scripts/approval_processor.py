"""
Approval Workflow Processor - Human-in-the-loop approval system
Monitors Pending_Approval, Approved, and Rejected folders
Executes approved actions and logs all decisions
"""

import os
import sys
import time
import logging
import json
import shutil
from pathlib import Path
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple

try:
    import yaml
except ImportError:
    print("Installing PyYAML...")
    os.system('pip install pyyaml')
    import yaml


class ApprovalProcessor:
    """Process human-in-the-loop approval requests."""
    
    # Approval thresholds
    PAYMENT_AUTO_APPROVE_LIMIT = 50.0  # Auto-approve payments under $50
    PAYMENT_REQUIRE_APPROVAL_LIMIT = 100.0  # Always require approval over $100
    
    # Expiration time (hours)
    APPROVAL_EXPIRATION_HOURS = 24
    
    def __init__(self, vault_path: str, dry_run: bool = False):
        """
        Initialize Approval Processor.
        
        Args:
            vault_path: Path to AI Employee vault
            dry_run: Don't execute actions, just log (default: False)
        """
        self.vault_path = Path(vault_path)
        self.dry_run = dry_run
        
        # Paths
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.approved = self.vault_path / 'Approved'
        self.rejected = self.vault_path / 'Rejected'
        self.done = self.vault_path / 'Done' / 'approvals'
        self.logs_dir = self.vault_path / 'Logs'
        
        # Ensure directories exist
        for dir_path in [self.pending_approval, self.approved, self.rejected, self.done, self.logs_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self._setup_logging()
        
        # Processed files cache
        self.processed_files = set()
        self._load_processed_cache()
    
    def _setup_logging(self):
        """Setup logging to file and console."""
        log_file = self.logs_dir / 'approval_processor.log'
        
        # Create logger
        self.logger = logging.getLogger('ApprovalProcessor')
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
    
    def _load_processed_cache(self):
        """Load previously processed files."""
        cache_file = self.vault_path.parent / 'cache' / 'processed_approvals.json'
        cache_file.parent.mkdir(parents=True, exist_ok=True)
        
        if cache_file.exists():
            try:
                self.processed_files = set(json.loads(cache_file.read_text()))
                self.logger.info(f"Loaded {len(self.processed_files)} processed approval IDs")
            except Exception as e:
                self.logger.warning(f"Could not load cache: {e}")
                self.processed_files = set()
    
    def _save_processed_cache(self):
        """Save processed files to cache."""
        cache_file = self.vault_path.parent / 'cache' / 'processed_approvals.json'
        ids_list = list(self.processed_files)[-500:]  # Keep last 500
        cache_file.write_text(json.dumps(ids_list, indent=2))
    
    def parse_approval_file(self, filepath: Path) -> Optional[Dict]:
        """
        Parse approval request file.
        
        Args:
            filepath: Path to approval file
            
        Returns:
            Parsed approval data or None
        """
        try:
            content = filepath.read_text(encoding='utf-8')
            
            # Split frontmatter and body
            if content.startswith('---'):
                parts = content.split('---', 2)
                if len(parts) >= 3:
                    frontmatter = parts[1].strip()
                    body = parts[2].strip()
                    
                    # Parse YAML
                    data = yaml.safe_load(frontmatter)
                    data['body'] = body
                    data['filepath'] = str(filepath)
                    data['filename'] = filepath.name
                    
                    return data
            
            self.logger.warning(f"Invalid approval file format: {filepath.name}")
            return None
            
        except Exception as e:
            self.logger.error(f"Error parsing approval file: {e}")
            return None
    
    def is_expired(self, approval_data: Dict) -> bool:
        """Check if approval has expired."""
        try:
            created_str = approval_data.get('created', '')
            if not created_str:
                return False  # No created date, don't expire
            
            created = datetime.fromisoformat(created_str)
            expires_str = approval_data.get('expires', '')
            
            if expires_str:
                expires = datetime.fromisoformat(expires_str)
                return datetime.now() > expires
            else:
                # Default 24 hour expiration
                return datetime.now() > (created + timedelta(hours=self.APPROVAL_EXPIRATION_HOURS))
                
        except Exception as e:
            self.logger.debug(f"Error checking expiration: {e}")
            return False
    
    def check_pending_approvals(self) -> List[Path]:
        """Check for pending approval files."""
        pending_files = []
        
        if self.pending_approval.exists():
            for file in self.pending_approval.glob('*.md'):
                # Check if expired
                data = self.parse_approval_file(file)
                if data:
                    if self.is_expired(data):
                        self.logger.warning(f"Expired approval: {file.name}")
                        # Move to Rejected
                        rejected_file = self.rejected / file.name
                        file.rename(rejected_file)
                        self._log_action('expired', file, data)
                    else:
                        pending_files.append(file)
        
        if pending_files:
            self.logger.info(f"Found {len(pending_files)} pending approvals")
        
        return pending_files
    
    def check_approved_files(self) -> List[Path]:
        """Check for approved files ready for execution."""
        approved_files = []
        
        if self.approved.exists():
            for file in self.approved.glob('*.md'):
                if file.name not in self.processed_files:
                    approved_files.append(file)
        
        if approved_files:
            self.logger.info(f"Found {len(approved_files)} approved files to process")
        
        return approved_files
    
    def check_rejected_files(self) -> List[Path]:
        """Check for rejected files."""
        rejected_files = []
        
        if self.rejected.exists():
            for file in self.rejected.glob('*.md'):
                if file.name not in self.processed_files:
                    rejected_files.append(file)
        
        if rejected_files:
            self.logger.info(f"Found {len(rejected_files)} rejected files to archive")
        
        return rejected_files
    
    def execute_action(self, approval_data: Dict) -> bool:
        """
        Execute approved action.
        
        Args:
            approval_data: Parsed approval data
            
        Returns:
            True if successful
        """
        action_type = approval_data.get('type', 'approval_request')
        action = approval_data.get('action', 'unknown')
        
        self.logger.info(f"Executing action: {action}")
        
        if self.dry_run:
            self.logger.info(f"[DRY RUN] Would execute: {action}")
            return True
        
        try:
            if action == 'payment':
                return self._execute_payment(approval_data)
            elif action == 'email_send':
                return self._execute_email(approval_data)
            elif action == 'social_post':
                return self._execute_social_post(approval_data)
            elif action == 'file_delete':
                return self._execute_file_delete(approval_data)
            elif action == 'file_move':
                return self._execute_file_move(approval_data)
            else:
                self.logger.warning(f"Unknown action type: {action}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error executing action: {e}")
            return False
    
    def _execute_payment(self, approval_data: Dict) -> bool:
        """Execute payment action."""
        amount = approval_data.get('amount', 0)
        recipient = approval_data.get('recipient', 'Unknown')
        reason = approval_data.get('reason', '')
        
        self.logger.info(f"Payment: ${amount} to {recipient} for {reason}")
        
        # In real implementation, this would call payment MCP or banking API
        # For now, just log the action
        
        self._log_action('payment_executed', Path(approval_data['filepath']), approval_data)
        
        return True
    
    def _execute_email(self, approval_data: Dict) -> bool:
        """Execute email send action using Email MCP server."""
        try:
            to = approval_data.get('to', '')
            subject = approval_data.get('subject', '')
            
            # Extract the clean email body from User Instructions or Reply Draft
            body = self._extract_email_body(approval_data)

            # Try to extract reply-to message ID if available
            in_reply_to = approval_data.get('in_reply_to', approval_data.get('gmail_id', ''))

            self.logger.info(f"Sending email to {to} with subject: {subject}")
            self.logger.info(f"Email body preview: {body[:100]}...")

            if self.dry_run:
                self.logger.info(f"[DRY RUN] Would send email to {to}")
                self._log_action('email_sent_dry_run', Path(approval_data['filepath']), approval_data)
                return True

            # Use Email MCP server to send email
            success = self._send_via_email_mcp(to, subject, body, in_reply_to)

            if success:
                self.logger.info(f"Email sent successfully to {to}")
                self._log_action('email_sent', Path(approval_data['filepath']), approval_data)
                return True
            else:
                self.logger.error("Failed to send email via Email MCP")
                self._log_action('email_failed', Path(approval_data['filepath']), approval_data)
                return False

        except Exception as e:
            self.logger.error(f"Error executing email send: {e}")
            self._log_action('email_error', Path(approval_data['filepath']), approval_data)
            return False

    def _extract_email_body(self, approval_data: Dict) -> str:
        """
        Extract clean email body from approval file.
        Looks for:
        1. Reply Draft section (between --- markers)
        2. User Instructions section
        3. Falls back to full body if neither found
        
        Args:
            approval_data: Parsed approval file data
            
        Returns:
            Clean email body text
        """
        body = approval_data.get('body', '')
        
        if not body:
            return ''
        
        # Try to extract Reply Draft first (between --- markers after "## Reply Draft")
        import re
        reply_draft_match = re.search(r'## Reply Draft\s*\n-?\n?\[?(.*?)\]?\s*\n-?\n?##', body, re.DOTALL)
        if reply_draft_match:
            draft = reply_draft_match.group(1).strip()
            if draft and draft != '[AI will draft the reply based on user instructions]':
                self.logger.info("Extracted body from Reply Draft section")
                return draft
        
        # Try to extract from User Instructions section
        user_instructions_match = re.search(r'## User Instructions\s*\n(.*?)(?=## Reason for Approval|$)', body, re.DOTALL)
        if user_instructions_match:
            instructions = user_instructions_match.group(1).strip()
            # Remove markdown formatting
            instructions = re.sub(r'\*\*(.*?)\*\*', r'\1', instructions)  # Remove bold
            instructions = re.sub(r'---\n(.*?)\n---', r'\1', instructions, flags=re.DOTALL)  # Remove quote markers
            if instructions:
                self.logger.info("Extracted body from User Instructions section")
                return instructions
        
        # Fallback: return full body (minus markdown headers)
        self.logger.warning("Could not extract clean body, using full body")
        # Remove markdown headers for cleaner output
        clean_body = re.sub(r'^## .*$', '', body, flags=re.MULTILINE)
        clean_body = re.sub(r'^### .*$', '', clean_body, flags=re.MULTILINE)
        clean_body = re.sub(r'^- \[.*$', '', clean_body, flags=re.MULTILINE)
        return clean_body.strip()

    def _send_via_email_mcp(self, to: str, subject: str, body: str, in_reply_to: str = None) -> bool:
        """
        Send email using Email MCP server.

        Args:
            to: Recipient email address
            subject: Email subject
            body: Email body
            in_reply_to: Message ID to reply to (optional)

        Returns:
            True if successful
        """
        try:
            # Import subprocess for MCP call
            import subprocess
            
            # Path to Email MCP server
            mcp_path = Path(__file__).parent.parent / 'mcp-servers' / 'email-mcp' / 'index.js'
            
            if not mcp_path.exists():
                self.logger.error(f"Email MCP server not found at {mcp_path}")
                # Fallback: try direct Gmail API call
                return self._send_via_gmail_api(to, subject, body, in_reply_to)
            
            # Create email data JSON
            email_data = {
                "to": to,
                "subject": subject,
                "body": body
            }
            
            if in_reply_to:
                email_data["inReplyTo"] = in_reply_to
            
            # Call MCP server via Node.js
            # Note: In production, you'd connect to MCP via proper protocol
            # For now, we'll use a simpler approach with Gmail API directly
            return self._send_via_gmail_api(to, subject, body, in_reply_to)
            
        except Exception as e:
            self.logger.error(f"Error in Email MCP call: {e}")
            return False

    def _send_via_gmail_api(self, to: str, subject: str, body: str, in_reply_to: str = None) -> bool:
        """
        Send email directly via Gmail API (fallback method).

        Args:
            to: Recipient email address
            subject: Email subject
            body: Email body
            in_reply_to: Message ID to reply to (optional)

        Returns:
            True if successful
        """
        try:
            # Import Gmail API libraries
            from google.oauth2.credentials import Credentials
            from googleapiclient.discovery import build
            import base64
            
            # Load credentials
            credentials_dir = self.vault_path / 'credentials'
            token_path = credentials_dir / 'gmail_token.json'
            creds_path = credentials_dir / 'gmail_credentials.json'
            
            if not creds_path.exists():
                self.logger.error("Gmail credentials not found")
                return False
            
            # Load token
            if not token_path.exists():
                self.logger.error("Gmail token not found. Please authenticate first.")
                return False
            
            # Load credentials
            import json
            token_data = json.loads(token_path.read_text())
            creds_data = json.loads(creds_path.read_text())
            
            # Create OAuth2 credentials
            from google_auth_oauthlib.flow import InstalledAppFlow
            from google.auth.transport.requests import Request
            
            creds = Credentials.from_authorized_user_file(token_path, [
                'https://www.googleapis.com/auth/gmail.send',
                'https://www.googleapis.com/auth/gmail.compose'
            ])
            
            # Refresh if needed
            if creds.expired and creds.refresh_token:
                creds.refresh(Request())
                token_path.write_text(creds.to_json())
            
            # Build Gmail service
            service = build('gmail', 'v1', credentials=creds)
            
            # Create email message
            message = self._create_gmail_message(to, subject, body, in_reply_to)
            
            # Send email
            sent_message = service.users().messages().send(
                userId='me',
                body=message
            ).execute()
            
            self.logger.info(f"Email sent successfully. Message ID: {sent_message['id']}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error sending email via Gmail API: {e}")
            return False

    def _create_gmail_message(self, to: str, subject: str, body: str, in_reply_to: str = None) -> dict:
        """
        Create Gmail API message.

        Args:
            to: Recipient email address
            subject: Email subject
            body: Email body
            in_reply_to: Message ID to reply to (optional)

        Returns:
            Gmail message dict with raw encoded content
        """
        import base64
        
        # Create email headers
        headers = [
            f"To: {to}",
            f"Subject: {subject}",
            'Content-Type: text/plain; charset="utf-8"',
            'MIME-Version: 1.0'
        ]
        
        # Add In-Reply-To header if provided
        if in_reply_to:
            headers.append(f"In-Reply-To: {in_reply_to}")
            headers.append(f"References: {in_reply_to}")
        
        # Combine headers and body
        email_content = '\r\n'.join(headers) + '\r\n\r\n' + body
        
        # Encode to base64
        encoded_email = base64.urlsafe_b64encode(email_content.encode('utf-8')).decode('utf-8')
        
        return {'raw': encoded_email}
    
    def _execute_social_post(self, approval_data: Dict) -> bool:
        """Execute social media post action."""
        platform = approval_data.get('platform', 'Unknown')
        content = approval_data.get('content', '')
        
        self.logger.info(f"Posting to {platform}: {content[:50]}...")
        
        # In real implementation, this would call social media MCP
        # For now, just log the action
        
        self._log_action('social_posted', Path(approval_data['filepath']), approval_data)
        
        return True
    
    def _execute_file_delete(self, approval_data: Dict) -> bool:
        """Execute file delete action."""
        file_path = approval_data.get('file', '')
        
        self.logger.info(f"Deleting file: {file_path}")
        
        if self.dry_run:
            self.logger.info(f"[DRY RUN] Would delete: {file_path}")
            return True
        
        try:
            file = Path(file_path)
            if file.exists():
                file.unlink()
                self.logger.info(f"Deleted: {file_path}")
                return True
            else:
                self.logger.warning(f"File not found: {file_path}")
                return False
        except Exception as e:
            self.logger.error(f"Error deleting file: {e}")
            return False
    
    def _execute_file_move(self, approval_data: Dict) -> bool:
        """Execute file move action."""
        source = approval_data.get('source', '')
        destination = approval_data.get('destination', '')
        
        self.logger.info(f"Moving file: {source} -> {destination}")
        
        if self.dry_run:
            self.logger.info(f"[DRY RUN] Would move: {source} -> {destination}")
            return True
        
        try:
            src = Path(source)
            dst = Path(destination)
            
            if src.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(src), str(dst))
                self.logger.info(f"Moved: {source} -> {destination}")
                return True
            else:
                self.logger.warning(f"Source not found: {source}")
                return False
        except Exception as e:
            self.logger.error(f"Error moving file: {e}")
            return False
    
    def _log_action(self, action_type: str, filepath: Path, approval_data: Dict):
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
                "actor": "approval_processor",
                "target": approval_data.get('action', 'unknown'),
                "parameters": {
                    "file": str(filepath),
                    "type": approval_data.get('type', 'approval_request'),
                    "amount": approval_data.get('amount', 0) if approval_data.get('action') == 'payment' else None,
                    "recipient": approval_data.get('recipient', ''),
                },
                "result": "success"
            }
            
            logs.append(entry)
            log_file.write_text(json.dumps(logs, indent=2))
            
        except Exception as e:
            self.logger.error(f"Error logging action: {e}")
    
    def process_approvals(self):
        """Process all approved files."""
        approved_files = self.check_approved_files()
        
        for filepath in approved_files:
            try:
                # Parse approval data
                approval_data = self.parse_approval_file(filepath)
                
                if not approval_data:
                    self.logger.error(f"Failed to parse: {filepath.name}")
                    continue
                
                # Execute action
                success = self.execute_action(approval_data)
                
                if success:
                    # Move to Done
                    done_file = self.done / filepath.name
                    shutil.move(str(filepath), str(done_file))
                    self.processed_files.add(filepath.name)
                    self._save_processed_cache()
                    self.logger.info(f"Processed and archived: {filepath.name}")
                else:
                    self.logger.error(f"Failed to process: {filepath.name}")
                    
            except Exception as e:
                self.logger.error(f"Error processing approval: {e}")
    
    def process_rejections(self):
        """Archive rejected files."""
        rejected_files = self.check_rejected_files()
        
        for filepath in rejected_files:
            try:
                # Parse rejection data
                approval_data = self.parse_approval_file(filepath)
                
                if approval_data:
                    self._log_action('rejected', filepath, approval_data)
                
                # Already in Rejected folder, just mark as processed
                self.processed_files.add(filepath.name)
                self._save_processed_cache()
                self.logger.info(f"Archived rejection: {filepath.name}")
                
            except Exception as e:
                self.logger.error(f"Error processing rejection: {e}")
    
    def run(self, once: bool = False):
        """
        Run the approval processor.
        
        Args:
            once: If True, run once and exit
        """
        self.logger.info("Starting Approval Processor")
        if self.dry_run:
            self.logger.info("DRY RUN MODE - No actions will be executed")
        
        try:
            while True:
                # Check pending
                pending = self.check_pending_approvals()
                if pending and not once:
                    self.logger.info(f"{len(pending)} approvals pending human action")
                
                # Process approved
                self.process_approvals()
                
                # Process rejections
                self.process_rejections()
                
                if once:
                    break
                
                # Wait 30 seconds
                self.logger.info("Sleeping for 30 seconds")
                time.sleep(30)
                
        except KeyboardInterrupt:
            self.logger.info("Approval Processor stopped by user")
        except Exception as e:
            self.logger.error(f"Processor error: {e}")
    
    def test(self) -> bool:
        """Test approval processor."""
        try:
            # Test folder access
            assert self.pending_approval.exists(), "Pending_Approval folder missing"
            assert self.approved.exists(), "Approved folder missing"
            assert self.rejected.exists(), "Rejected folder missing"
            
            # Test file operations
            test_file = self.pending_approval / 'test_approval.md'
            test_content = """---
type: test
action: test
created: 2026-03-01T10:00:00Z
---

Test approval
"""
            test_file.write_text(test_content)
            
            # Parse test
            data = self.parse_approval_file(test_file)
            assert data is not None, "Failed to parse test file"
            
            # Cleanup
            test_file.unlink()
            
            self.logger.info("All tests passed")
            return True
            
        except Exception as e:
            self.logger.error(f"Test failed: {e}")
            return False


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Approval Workflow Processor')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--dry-run', action='store_true',
                       help='Don\'t execute actions, just log')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--check', action='store_true',
                       help='Check pending approvals')
    parser.add_argument('--process', action='store_true',
                       help='Process approved files')
    parser.add_argument('--test', action='store_true',
                       help='Run tests')
    parser.add_argument('--simulate', action='store_true',
                       help='Simulate approval workflow')
    
    args = parser.parse_args()
    
    # Create processor
    processor = ApprovalProcessor(
        vault_path=args.vault,
        dry_run=args.dry_run
    )
    
    if args.test:
        print("Running approval processor tests...")
        if processor.test():
            print("✓ All tests passed")
        else:
            print("✗ Tests failed")
        return
    
    if args.check:
        print("Checking pending approvals...")
        pending = processor.check_pending_approvals()
        if pending:
            print(f"\nPending approvals ({len(pending)}):")
            for file in pending:
                data = processor.parse_approval_file(file)
                if data:
                    print(f"  - {file.name}: {data.get('action', 'unknown')} - {data.get('reason', '')[:50]}")
        else:
            print("No pending approvals")
        return
    
    if args.process:
        print("Processing approved files...")
        processor.process_approvals()
        return
    
    if args.simulate:
        print("Simulating approval workflow...")
        # Create test approval
        test_file = processor.pending_approval / 'SIMULATED_PAYMENT.md'
        test_content = """---
type: approval_request
action: payment
amount: 250.00
recipient: Test Vendor
reason: Test payment
created: """ + datetime.now().isoformat() + """
---

## Payment Details

- Amount: $250.00
- To: Test Vendor

## To Approve

Move this file to /Approved folder.
"""
        test_file.write_text(test_content)
        print(f"Created simulated approval: {test_file.name}")
        print("Move it to /Approved to test processing")
        return
    
    # Run continuously
    processor.run(once=args.once)


if __name__ == '__main__':
    main()
