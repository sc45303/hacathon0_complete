"""
Approval Request Creator - Creates approval requests from plans
When a plan requires approval (e.g., email reply), this script creates the approval file
"""

import os
import sys
import time
import logging
import json
import re
from pathlib import Path
from datetime import datetime, timedelta
from typing import List, Dict, Optional

try:
    import yaml
except ImportError:
    print("Installing PyYAML...")
    os.system('pip install pyyaml')
    import yaml


class ApprovalRequestCreator:
    """Create approval requests from plans that require human approval."""

    def __init__(self, vault_path: str):
        """
        Initialize Approval Request Creator.

        Args:
            vault_path: Path to AI Employee vault
        """
        self.vault_path = Path(vault_path)

        # Paths
        self.plans = self.vault_path / 'Plans'
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.logs_dir = self.vault_path / 'Logs'

        # Ensure directories exist
        for dir_path in [self.pending_approval, self.plans, self.needs_action, self.logs_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)

        # Setup logging
        self._setup_logging()

    def _setup_logging(self):
        """Setup logging to file and console."""
        log_file = self.logs_dir / 'approval_creator.log'

        # Create logger
        self.logger = logging.getLogger('ApprovalRequestCreator')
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

    def parse_plan(self, plan_file: Path) -> Optional[Dict]:
        """
        Parse plan file and extract approval requirements.

        Args:
            plan_file: Path to plan file

        Returns:
            Plan data dict or None
        """
        try:
            content = plan_file.read_text(encoding='utf-8')

            # Parse frontmatter
            metadata = {}
            body = content

            if content.startswith('---'):
                parts = content.split('---', 2)
                if len(parts) >= 3:
                    try:
                        metadata = yaml.safe_load(parts[1])
                        body = parts[2]
                    except Exception as e:
                        self.logger.warning(f"Could not parse frontmatter: {e}")

            # Extract steps from body
            steps = self._extract_steps(body)

            # Extract email/action details
            action_details = self._extract_action_details(body, metadata)

            return {
                'filepath': str(plan_file),
                'filename': plan_file.name,
                'metadata': metadata,
                'body': body,
                'steps': steps,
                'action_details': action_details,
                'requires_approval': metadata.get('requires_approval', False)
            }

        except Exception as e:
            self.logger.error(f"Error parsing plan: {e}")
            return None

    def _extract_steps(self, body: str) -> List[Dict]:
        """Extract steps from plan body."""
        steps = []
        
        # Find step sections
        step_pattern = r'### Step (\d+): ([^\n]+)\n(.*?)(?=### Step \d+:|$)'
        matches = re.findall(step_pattern, body, re.DOTALL)

        for match in matches:
            step_num, step_name, step_content = match
            steps.append({
                'number': int(step_num),
                'name': step_name.strip(),
                'content': step_content.strip()
            })

        return steps

    def _extract_action_details(self, body: str, metadata: Dict) -> Dict:
        """Extract action details from plan."""
        details = {
            'type': metadata.get('task_type', 'unknown'),
            'source': metadata.get('source', ''),
            'subject': '',
            'to': '',
            'body': '',
            'reply_instructions': ''
        }

        # Try to find email-related information
        # Look for reply instructions in notes section
        notes_match = re.search(r'## Notes\n(.*?)(?=## |$)', body, re.DOTALL)
        if notes_match:
            notes = notes_match.group(1)
            
            # Look for user instructions
            if 'User Notes Section:' in notes:
                user_notes = notes.split('User Notes Section:')[1]
                details['reply_instructions'] = user_notes.strip()

        # Look for email content in body
        email_content_match = re.search(r'## Email Content\n(.*?)(?=## |$)', body, re.DOTALL)
        if email_content_match:
            details['original_email'] = email_content_match.group(1).strip()

        return details

    def create_approval_request(self, plan_data: Dict, reply_draft: str = None) -> Optional[Path]:
        """
        Create approval request file.

        Args:
            plan_data: Parsed plan data
            reply_draft: Draft reply content (if email reply)

        Returns:
            Path to created approval file or None
        """
        try:
            timestamp = datetime.now()
            action_type = plan_data['metadata'].get('task_type', 'unknown')
            source_file = plan_data['metadata'].get('source', '')

            # Extract email details if available
            action_details = plan_data.get('action_details', {})
            
            # Determine approval type and create content
            if action_type == 'email_reply':
                approval_content = self._create_email_approval_content(
                    plan_data, reply_draft, timestamp
                )
            else:
                approval_content = self._create_general_approval_content(
                    plan_data, timestamp
                )

            # Generate safe filename
            safe_name = re.sub(r'[^\w\s-]', '', action_type)[:20]
            timestamp_str = timestamp.strftime('%Y%m%d_%H%M%S')
            filename = f"APPROVAL_{safe_name}_{timestamp_str}.md"

            # Save approval file
            approval_file = self.pending_approval / filename
            approval_file.write_text(approval_content, encoding='utf-8')

            self.logger.info(f"Created approval request: {filename}")
            self._log_action('approval_created', approval_file, plan_data)

            return approval_file

        except Exception as e:
            self.logger.error(f"Error creating approval request: {e}")
            return None

    def _create_email_approval_content(self, plan_data: Dict, reply_draft: str, timestamp: datetime) -> str:
        """Create email reply approval content."""
        action_details = plan_data.get('action_details', {})
        metadata = plan_data.get('metadata', {})
        
        # Get source email info
        source_file = action_details.get('source', '')
        original_email = action_details.get('original_email', '')
        reply_instructions = action_details.get('reply_instructions', '')

        # If no reply draft provided, create placeholder
        if not reply_draft:
            reply_draft = """[AI will draft the reply here based on email content and user instructions]

Example:
```
Dear Sender,

Thank you for your email. [Response based on context]

Best regards,
Your Name
```"""

        expires = timestamp + timedelta(hours=24)

        content = f"""---
type: approval_request
action: email_send
created: {timestamp.isoformat()}
expires: {expires.isoformat()}
status: pending
priority: normal
source_plan: {plan_data['filename']}
---

# Approval Request: Send Email Reply

## Action Type
`email_send`

## Description
Send reply email based on plan and user instructions

## Email Details

**To:** [Will be extracted from original email]  
**From:** AI Employee  
**Subject:** Re: [Will be extracted from original email]  
**In-Reply-To:** [Gmail Message ID]

## Reply Draft

{reply_draft}

## Original Email

**Source:** `{source_file}`

{original_email[:500] if original_email else '[Original email content available in source file]'}

## User Instructions

{reply_instructions if reply_instructions else '[No specific instructions provided - AI to draft appropriate response]'}

## Plan Steps

"""
        # Add steps from plan
        for step in plan_data.get('steps', [])[:5]:  # First 5 steps max
            content += f"- Step {step['number']}: {step['name']}\n"

        content += f"""

## Reason for Approval
This is an outgoing email that requires human approval before sending (Silver Tier policy).

## Instructions

### To Approve
1. Review the email draft above
2. **Move this file to the `/Approved` folder**
3. The AI will send the email automatically via Email MCP

### To Reject
1. **Move this file to the `/Rejected` folder**
2. Optionally add a comment explaining why

### To Request Changes
1. Add comments below with suggested changes
2. Move file back to `/Pending_Approval`

## Comments
<!-- Add comments below -->

---
*Created by AI Employee - Silver Tier*  
*Expires: {expires.strftime('%Y-%m-%d %H:%M')}*  
**Note:** Email will be sent via Gmail API after approval
"""

        return content

    def _create_general_approval_content(self, plan_data: Dict, timestamp: datetime) -> str:
        """Create general approval content for non-email actions."""
        metadata = plan_data.get('metadata', {})
        expires = timestamp + timedelta(hours=24)

        content = f"""---
type: approval_request
action: {metadata.get('task_type', 'unknown')}
created: {timestamp.isoformat()}
expires: {expires.isoformat()}
status: pending
priority: normal
source_plan: {plan_data['filename']}
---

# Approval Request: {metadata.get('task_type', 'Unknown Action')}

## Action Type
`{metadata.get('task_type', 'unknown')}`

## Description
Execute action based on approved plan

## Plan Summary

**Task Type:** {metadata.get('task_type', 'unknown').replace('_', ' ').title()}
**Estimated Duration:** {metadata.get('estimated_duration', 'Unknown')}
**Source:** `{metadata.get('source', 'Unknown')}`

## Steps

"""
        # Add steps from plan
        for step in plan_data.get('steps', [])[:5]:
            content += f"- Step {step['number']}: {step['name']}\n"

        content += f"""

## Reason for Approval
This action requires human approval before execution (Silver Tier policy).

## Instructions

### To Approve
1. Review the plan details above
2. **Move this file to the `/Approved` folder**
3. The AI will execute the action automatically

### To Reject
1. **Move this file to the `/Rejected` folder**
2. Optionally add a comment explaining why

### To Request Changes
1. Add comments below with suggested changes
2. Move file back to `/Pending_Approval`

## Comments
<!-- Add comments below -->

---
*Created by AI Employee - Silver Tier*  
*Expires: {expires.strftime('%Y-%m-%d %H:%M')}*
"""

        return content

    def _log_action(self, action_type: str, filepath: Path, plan_data: Dict):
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
                "actor": "approval_creator",
                "target": plan_data.get('filename', 'unknown'),
                "parameters": {
                    "task_type": plan_data.get('metadata', {}).get('task_type', 'unknown'),
                    "approval_file": str(filepath)
                },
                "result": "success"
            }

            logs.append(entry)
            log_file.write_text(json.dumps(logs, indent=2))

        except Exception as e:
            self.logger.error(f"Error logging action: {e}")

    def process_email_files(self) -> List[Path]:
        """
        Process EMAIL files in Done/email/ folder and create approval requests.
        Scans for files with "ACTION REQUIRED" in User Notes Section.

        Returns:
            List of created approval files
        """
        created_approvals = []
        done_email = self.vault_path / 'Done' / 'email'
        processed_cache = self.vault_path / 'cache' / 'email_approvals_processed.json'

        if not done_email.exists():
            return created_approvals

        # Load processed cache
        processed_emails = set()
        if processed_cache.exists():
            try:
                processed_emails = set(json.loads(processed_cache.read_text()))
            except:
                pass

        # Find EMAIL files that need approval
        email_files = [f for f in done_email.glob('EMAIL_*.md') if f.name not in processed_emails]

        for email_file in email_files:
            try:
                # Check if file has ACTION REQUIRED in User Notes Section
                content = email_file.read_text(encoding='utf-8')

                # Look for ACTION REQUIRED marker
                if 'ACTION REQUIRED' not in content:
                    continue

                # Extract user notes section
                user_notes_match = re.search(r'\*\*User Notes Section:\*\*(.*?)(?=---|\Z)', content, re.DOTALL)
                if not user_notes_match:
                    continue

                user_notes = user_notes_match.group(1).strip()

                # Extract email metadata
                metadata_match = re.search(r'---\n(.*?)\n---', content, re.DOTALL)
                email_metadata = {}
                if metadata_match:
                    try:
                        email_metadata = yaml.safe_load(metadata_match.group(1))
                    except:
                        pass

                # Extract email content
                email_content_match = re.search(r'## Email Content\n(.*?)(?=## |$)', content, re.DOTALL)
                email_content = email_content_match.group(1).strip() if email_content_match else ''

                # Extract reply draft if provided
                reply_draft_match = re.search(r'\*\*Reply Draft:\*\*\n---\n(.*?)\n---', content, re.DOTALL)
                reply_draft = reply_draft_match.group(1).strip() if reply_draft_match else None

                # If no reply draft found, try to extract from User Notes Section
                if not reply_draft:
                    user_notes_match = re.search(r'\*\*User Notes Section:\*\*(.*?)(?=\n---\n*Created by|\Z)', content, re.DOTALL)
                    if user_notes_match:
                        user_notes = user_notes_match.group(1).strip()
                        # Look for reply draft within user notes (between --- markers)
                        # The --- can appear anywhere in the text
                        notes_reply_match = re.search(r'\n---\n(.*?)\n---', user_notes, re.DOTALL)
                        if notes_reply_match:
                            reply_draft = notes_reply_match.group(1).strip()
                            # Remove "Subject:" line if present
                            reply_draft = re.sub(r'^Subject:.*$\n', '', reply_draft, flags=re.MULTILINE)
                            self.logger.info(f"Extracted reply draft from user notes: {reply_draft[:50]}...")
                        else:
                            self.logger.warning(f"Could not find --- markers in user_notes: {user_notes[:100]}")
                else:
                    # Extract user notes separately
                    user_notes_match = re.search(r'\*\*User Notes Section:\*\*(.*?)(?=\n---\n*Created by|\Z)', content, re.DOTALL)
                    user_notes = user_notes_match.group(1).strip() if user_notes_match else ''
                
                self.logger.info(f"Final reply_draft: {'YES' if reply_draft else 'NO'}")
                self.logger.info(f"Final user_notes length: {len(user_notes)}")

                # Create approval request
                approval_file = self.create_approval_request_from_email(
                    email_file, email_metadata, email_content, user_notes, reply_draft
                )

                if approval_file:
                    created_approvals.append(approval_file)
                    processed_emails.add(email_file.name)

                    # Save cache
                    processed_cache.write_text(json.dumps(list(processed_emails), indent=2))

            except Exception as e:
                self.logger.error(f"Error processing email {email_file.name}: {e}")

        return created_approvals

    def create_approval_request_from_email(
        self, email_file: Path, metadata: Dict, email_content: str,
        user_notes: str, reply_draft: str = None
    ) -> Optional[Path]:
        """
        Create approval request directly from EMAIL file.

        Args:
            email_file: Path to email file
            metadata: Email metadata (from, to, subject, etc.)
            email_content: Original email content
            user_notes: User instructions from User Notes Section
            reply_draft: Optional draft reply

        Returns:
            Path to created approval file
        """
        try:
            timestamp = datetime.now()
            expires = timestamp + timedelta(hours=24)

            # Extract email details
            from_addr = metadata.get('from', 'Unknown')
            to_addr = metadata.get('to', '')
            subject = metadata.get('subject', 'No Subject')
            gmail_id = metadata.get('gmail_id', '')

            # If no reply draft, create placeholder
            if not reply_draft:
                reply_draft = """[AI will draft the reply based on user instructions]"""

            # Generate safe filename
            safe_subject = re.sub(r'[^\w\s-]', '', subject)[:30]
            timestamp_str = timestamp.strftime('%Y%m%d_%H%M%S')
            filename = f"APPROVAL_email_{safe_subject}_{timestamp_str}.md"

            # Escape subject for YAML (quote if contains special chars)
            yaml_subject = subject.replace('"', '\\"')
            yaml_reply_draft = reply_draft.replace('"', '\\"')

            # Extract just the reply content (between --- markers if present)
            clean_reply = reply_draft
            reply_match = re.search(r'---\n(.*?)\n---', reply_draft, re.DOTALL)
            if reply_match:
                clean_reply = reply_match.group(1).strip()
            else:
                # Try to extract from user notes (look for content after --- in user_notes)
                notes_reply_match = re.search(r'---\n(.*?)\n---', user_notes, re.DOTALL)
                if notes_reply_match:
                    clean_reply = notes_reply_match.group(1).strip()

            content = f"""---
type: approval_request
action: email_send
created: {timestamp.isoformat()}
expires: {expires.isoformat()}
status: pending
priority: normal
source_email: {email_file.name}
gmail_id: {gmail_id}
to: "{from_addr.split('<')[-1].rstrip('>') if '<' in from_addr else from_addr}"
subject: "Re: {yaml_subject}"
---

# Approval Request: Send Email Reply

## Action Type
`email_send`

## Description
Send reply email based on user instructions

## Email Details

**To:** {from_addr.split('<')[-1].rstrip('>') if '<' in from_addr else from_addr}
**From:** AI Employee
**Subject:** Re: {subject}
**In-Reply-To:** {gmail_id}

## Reply Draft

---
{clean_reply}
---

## Original Email

**From:** {from_addr}
**Subject:** {subject}

{email_content[:500] if email_content else '[Email content available in source file]'}

## User Instructions

{user_notes}

## Reason for Approval
This is an outgoing email that requires human approval before sending (Silver Tier policy).

## Instructions

### To Approve
1. Review the email draft above
2. **Move this file to the `/Approved` folder**
3. The AI will send the email automatically via Gmail API

### To Reject
1. **Move this file to the `/Rejected` folder**
2. Optionally add a comment explaining why

### To Request Changes
1. Add comments below with suggested changes
2. Move file back to `/Pending_Approval`

## Comments
<!-- Add comments below -->

---
*Created by AI Employee - Silver Tier*
*Expires: {expires.strftime('%Y-%m-%d %H:%M')}*
**Note:** Email will be sent via Gmail API after approval
"""

            # Save approval file
            approval_file = self.pending_approval / filename
            approval_file.write_text(content, encoding='utf-8')

            self.logger.info(f"Created approval request from email: {filename}")
            self._log_action('approval_created_from_email', approval_file, {
                'source_email': email_file.name,
                'subject': subject
            })

            return approval_file

        except Exception as e:
            self.logger.error(f"Error creating approval from email: {e}")
            return None

    def process_plans(self) -> List[Path]:
        """
        Process all plans in Plans/ folder and create approval requests.

        Returns:
            List of created approval files
        """
        created_approvals = []

        if not self.plans.exists():
            self.logger.warning(f"Plans folder not found: {self.plans}")
            return created_approvals

        # Find plans that need approval
        plan_files = list(self.plans.glob('PLAN_*.md'))

        for plan_file in plan_files:
            try:
                # Parse plan
                plan_data = self.parse_plan(plan_file)

                if not plan_data:
                    continue

                # Check if approval required
                if plan_data.get('requires_approval'):
                    # Only create approval for specific action types
                    task_type = plan_data.get('metadata', {}).get('task_type', 'unknown')

                    # Skip file_processing tasks (they don't need approval)
                    if task_type == 'file_processing':
                        self.logger.info(f"Skipping approval for file_processing task: {plan_file.name}")
                        continue

                    # Create approval request
                    approval_file = self.create_approval_request(plan_data)
                    if approval_file:
                        created_approvals.append(approval_file)
                else:
                    self.logger.debug(f"No approval needed: {plan_file.name}")

            except Exception as e:
                self.logger.error(f"Error processing plan {plan_file.name}: {e}")

        return created_approvals

    def test(self) -> bool:
        """Test approval request creator."""
        try:
            # Test folder access
            assert self.plans.exists(), "Plans folder missing"
            assert self.pending_approval.exists(), "Pending_Approval folder missing"

            # Test with sample plan
            sample_plan = self.plans / 'PLAN_test_email.md'
            sample_content = """---
type: execution_plan
task: EMAIL_test.md
task_type: email_reply
requires_approval: true
---

# Execution Plan: EMAIL_test.md

## Steps

### Step 1: Read email
- [ ] Read and understand email

### Step 2: Draft reply
- [ ] Draft reply

### Step 3: Send email
- [ ] Send via Gmail API
"""
            sample_plan.write_text(sample_content)

            # Parse and create approval
            plan_data = self.parse_plan(sample_plan)
            assert plan_data is not None, "Should parse plan"
            assert plan_data['requires_approval'] == True, "Should require approval"

            approval_file = self.create_approval_request(plan_data, "Test reply draft")
            assert approval_file is not None, "Should create approval file"
            assert approval_file.exists(), "Approval file should exist"

            # Cleanup
            sample_plan.unlink()
            approval_file.unlink()

            self.logger.info("All tests passed")
            return True

        except Exception as e:
            self.logger.error(f"Test failed: {e}")
            return False

    def run(self, once: bool = False):
        """
        Run approval request creator.

        Args:
            once: If True, run once and exit
        """
        self.logger.info("Starting Approval Request Creator")

        try:
            while True:
                # Process plans (original method)
                plan_approvals = self.process_plans()

                # Process email files (NEW method)
                email_approvals = self.process_email_files()

                total_approvals = len(plan_approvals) + len(email_approvals)

                if total_approvals:
                    self.logger.info(f"Created {total_approvals} approval requests ({len(plan_approvals)} from plans, {len(email_approvals)} from emails)")

                if once:
                    break

                # Wait 2 minutes
                self.logger.info("Sleeping for 2 minutes")
                time.sleep(120)

        except KeyboardInterrupt:
            self.logger.info("Approval Request Creator stopped by user")
        except Exception as e:
            self.logger.error(f"Creator error: {e}")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Approval Request Creator')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--plan', type=str, help='Create approval for specific plan file')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--test', action='store_true',
                       help='Run tests')

    args = parser.parse_args()

    # Create creator
    creator = ApprovalRequestCreator(vault_path=args.vault)

    if args.test:
        print("Running Approval Request Creator tests...")
        if creator.test():
            print("✓ All tests passed")
        else:
            print("✗ Tests failed")
        return

    if args.plan:
        # Create approval for specific plan
        plan_file = Path(args.plan)
        if plan_file.exists():
            plan_data = creator.parse_plan(plan_file)
            if plan_data and plan_data.get('requires_approval'):
                approval_file = creator.create_approval_request(plan_data)
                print(f"Created approval request: {approval_file.name}")
            else:
                print("Plan doesn't require approval")
        else:
            print(f"Plan file not found: {plan_file}")
        return

    # Run continuously
    creator.run(once=args.once)


if __name__ == '__main__':
    main()
