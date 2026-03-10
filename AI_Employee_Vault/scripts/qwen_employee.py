"""
QWEN AI EMPLOYEE - DIRECT COMMAND INTERFACE

Talk to your AI Employee directly via CLI, just like chatting!

Usage:
    qwen-employee "Send email to john@example.com about meeting tomorrow"
    qwen-employee "Post on LinkedIn about our new product"
    qwen-employee "What tasks are pending?"
"""

import sys
import re
import json
from pathlib import Path
from datetime import datetime

# Import skill registry
sys.path.insert(0, str(Path(__file__).parent))
from qwen_skill_registry import create_skill_registry


class AIEmployeeChat:
    """Direct chat interface for AI Employee."""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.registry = create_skill_registry(vault_path)
        
        self.inbox_dir = self.vault_path / "Inbox"
        self.inbox_dir.mkdir(parents=True, exist_ok=True)

    def process_command(self, message: str) -> str:
        """Process natural language command and execute immediately."""
        message_lower = message.lower()
        
        # Detect intent
        if any(word in message_lower for word in ["send email", "email to", "send to"]):
            return self._handle_email(message)
        
        elif any(word in message_lower for word in ["post on linkedin", "linkedin post", "post linkedin"]):
            return self._handle_linkedin_post(message)
        
        elif any(word in message_lower for word in ["create linkedin", "linkedin about", "linkedin content"]):
            return self._handle_linkedin_content(message)
        
        elif "status" in message_lower or "what's happening" in message_lower:
            return self._handle_status(message)
        
        elif "pending" in message_lower or "approve" in message_lower:
            return self._handle_pending(message)
        
        elif "help" in message_lower:
            return self._handle_help(message)
        
        else:
            # General task - create task in Inbox
            return self._handle_general_task(message)

    def _handle_email(self, message: str) -> str:
        """Handle email sending request - follows AI Employee workflow."""
        email_pattern = r'(?:email|to)\s+([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})'
        subject_pattern = r'(?:subject|about|re)\s*[:\-]?\s*(.+?)(?:\s*with|\s*and|\s*body|$)'
        
        to_match = re.search(email_pattern, message, re.IGNORECASE)
        subject_match = re.search(subject_pattern, message, re.IGNORECASE)
        
        if not to_match:
            return "[ERROR] I couldn't find an email address. Please say: 'Send email to address@example.com'"
        
        to_email = to_match.group(1)
        subject = subject_match.group(1).strip() if subject_match else "Message from AI Employee"
        
        # Extract body
        body_start = message.lower().find(" saying ")
        if body_start == -1:
            body_start = message.lower().find(" with message ")
        if body_start == -1:
            body_start = message.lower().find(" body ")
        
        if body_start > 0:
            body = message[body_start:].strip()
            for prefix in [" saying ", " with message ", " body "]:
                if body.lower().startswith(prefix):
                    body = body[len(prefix):].strip()
                    break
        else:
            body = f"Message: {subject}"
        
        # STEP 1: Create task in Inbox (not directly in Pending_Approval!)
        timestamp = datetime.now().isoformat()
        task_id = f"EMAIL_REQ_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        task_content = f"""---
type: email_request
task_id: {task_id}
created: {timestamp}
source: qwen-employee-cli
to: {to_email}
subject: {subject}
priority: medium
status: new
---

# Email Request from CLI

**User Command:** {message}

**Extracted Details:**
- To: {to_email}
- Subject: {subject}
- Body: {body}

---
## AI Employee Workflow Instructions

1. Qwen Reasoning Loop will process this from Inbox/
2. Create Plan.md in Plans/ folder
3. Create email draft in Pending_Approval/
4. Wait for human approval (move to Approved/)
5. Execute via MCP (send_email_via_mcp skill)
6. Log action in Logs/
7. Move to Done/email/
8. Update Dashboard.md
"""
        
        # Save to Inbox (Qwen Reasoning Loop will pick it up)
        filename = f"{task_id}.md"
        filepath = self.inbox_dir / filename
        filepath.write_text(task_content, encoding="utf-8")
        
        return (
            f"[OK] Email request created in Inbox!\n\n"
            f"To: {to_email}\n"
            f"Subject: {subject}\n\n"
            f"WORKFLOW STATUS:\n"
            f"1. Task saved to: Inbox/{filename}\n"
            f"2. Qwen Reasoning Loop will process it (within 30 seconds)\n"
            f"3. Email draft will be created in: Pending_Approval/\n"
            f"4. YOU must approve: move Pending_Approval\\EMAIL_*.md Approved/\n"
            f"5. Email will be sent automatically via MCP\n"
            f"6. Result logged in: Done/email/\n\n"
            f"Check Plans/ folder for the action plan."
        )

    def _handle_linkedin_post(self, message: str) -> str:
        """Handle LinkedIn post request - follows AI Employee workflow."""
        content_patterns = [
            r'post on linkedin\s+(?:about\s+)?(.+)',
            r'linkedin post\s+(?:about\s+)?(.+)',
            r'post linkedin\s+(.+)'
        ]
        
        content = None
        for pattern in content_patterns:
            match = re.search(pattern, message, re.IGNORECASE)
            if match:
                content = match.group(1).strip()
                break
        
        if not content:
            content = "AI Employee Update - Automated social media posting"
        
        # Generate hashtags
        hashtags = self._extract_hashtags(message)
        if not hashtags:
            hashtags = ["AI", "Automation", "Productivity"]
        
        # STEP 1: Create task in Inbox (not directly in Pending_Approval!)
        timestamp = datetime.now().isoformat()
        task_id = f"LINKEDIN_REQ_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        hashtag_str = ' '.join([f'#{h}' for h in hashtags])
        
        task_content = f"""---
type: linkedin_request
task_id: {task_id}
created: {timestamp}
source: qwen-employee-cli
post_type: sales
priority: medium
status: new
hashtags: {hashtags}
---

# LinkedIn Post Request from CLI

**User Command:** {message}

**Post Details:**
- Content: {content}
- Hashtags: {hashtag_str}
- Type: sales/lead generation

---
## AI Employee Workflow Instructions

1. Qwen Reasoning Loop will process this from Inbox/
2. Create Plan.md in Plans/ folder
3. Generate full LinkedIn post with proper formatting
4. Create post draft in Pending_Approval/
5. Wait for human approval (move to Approved/)
6. Execute via MCP (post_to_linkedin_via_mcp skill)
7. Log action in Logs/
8. Move to Done/social/linkedin/
9. Update Dashboard.md

**NOTE:** Do NOT use browser automation! Use MCP server integration only.
"""
        
        # Save to Inbox (Qwen Reasoning Loop will pick it up)
        filename = f"{task_id}.md"
        filepath = self.inbox_dir / filename
        filepath.write_text(task_content, encoding="utf-8")
        
        hashtag_display = ' '.join(['#' + h for h in hashtags])
        
        return (
            f"[OK] LinkedIn post request created in Inbox!\n\n"
            f"Content: {content[:100]}...\n"
            f"Hashtags: {hashtag_display}\n\n"
            f"WORKFLOW STATUS:\n"
            f"1. Task saved to: Inbox/{filename}\n"
            f"2. Qwen Reasoning Loop will process it (within 30 seconds)\n"
            f"3. LinkedIn post draft will be created in: Pending_Approval/\n"
            f"4. YOU must approve: move Pending_Approval\\LINKEDIN_*.md Approved/\n"
            f"5. Post will be published automatically via MCP\n"
            f"6. Result logged in: Done/social/linkedin/\n\n"
            f"Check Plans/ folder for the action plan.\n\n"
            f"IMPORTANT: No browser automation - uses MCP integration only!"
        )

    def _handle_linkedin_content(self, message: str) -> str:
        """Handle LinkedIn content generation request."""
        return self._handle_linkedin_post(message)

    def _handle_status(self, message: str) -> str:
        """Handle status request."""
        status = self.registry.get_vault_status()
        
        response = "AI Employee Status\n\n"
        response += f"Inbox: {status.get('inbox_count', 0)} items\n"
        response += f"Needs Action: {status.get('needs_action_count', 0)} items\n"
        response += f"Pending Approval: {status.get('pending_approval_count', 0)} items\n"
        response += f"Plans: {status.get('plans_count', 0)} active\n"
        response += f"Done: {status.get('done_count', 0)} completed\n"
        
        return response

    def _handle_pending(self, message: str) -> str:
        """Handle pending approvals request."""
        pending_dir = self.vault_path / "Pending_Approval"
        
        if not pending_dir.exists():
            return "No pending approvals!"
        
        pending_files = list(pending_dir.glob("*.md"))
        
        if not pending_files:
            return "No pending approvals!"
        
        response = f"{len(pending_files)} Pending Approval(s):\n\n"
        
        for i, file in enumerate(pending_files[:5], 1):
            content = file.read_text(encoding='utf-8')
            
            file_type = "Unknown"
            if "type: email" in content:
                file_type = "Email"
            elif "type: linkedin" in content:
                file_type = "LinkedIn"
            elif "type: approval" in content:
                file_type = "Approval"
            
            response += f"{i}. {file_type} - {file.name}\n"
        
        if len(pending_files) > 5:
            response += f"\n... and {len(pending_files) - 5} more\n"
        
        response += "\nTo approve all, run:\n   move Pending_Approval\\*.md Approved/\n"
        
        return response

    def _handle_general_task(self, message: str) -> str:
        """Handle general task - follows AI Employee workflow."""
        timestamp = datetime.now().isoformat()
        task_id = f"CHAT_TASK_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        task_content = f"""---
type: chat_task
task_id: {task_id}
created: {timestamp}
source: qwen-employee-cli
priority: medium
status: new
---

# Task from CLI Chat

**User Command:**

{message}

---
## AI Employee Workflow Instructions

1. Qwen Reasoning Loop will process this from Inbox/
2. Analyze task requirements
3. Create Plan.md in Plans/ folder with structured steps
4. Execute steps via Agent Skills
5. If approval needed -> Create request in Pending_Approval/
6. After approval -> Execute via MCP
7. Log all actions in Logs/
8. Move completed task to Done/
9. Update Dashboard.md
"""
        
        filename = f"{task_id}.md"
        filepath = self.inbox_dir / filename
        filepath.write_text(task_content, encoding="utf-8")
        
        return (
            f"[OK] Task created in Inbox!\n\n"
            f"Task: {message[:100]}...\n\n"
            f"WORKFLOW STATUS:\n"
            f"1. Task saved to: Inbox/{filename}\n"
            f"2. Qwen Reasoning Loop will process it (within 30 seconds)\n"
            f"3. Action plan will be created in: Plans/\n"
            f"4. If approval needed: Pending_Approval/\n"
            f"5. After completion: Done/\n\n"
            f"Check Plans/ folder for the action plan."
        )

    def _handle_help(self, message: str) -> str:
        """Show help message."""
        return """
AI Employee - Command Help

EMAIL:
  - Send email to john@example.com about meeting tomorrow
  - Email to team@company.com saying "Lunch at 12pm"

LINKEDIN:
  - Post on LinkedIn about our new AI system
  - LinkedIn post about productivity tips

STATUS:
  - What's the status?
  - Show pending approvals
  - What tasks are pending?

GENERAL:
  - Follow up with all clients from last week
  - Create summary report of this month

EXAMPLES:
  qwen-employee "Send email to boss@company.com about project update"
  qwen-employee "Post on LinkedIn about our team's achievement"
  qwen-employee "What tasks are pending?"
  qwen-employee "Show me the status"
"""

    def _extract_hashtags(self, message: str) -> list:
        """Extract or generate relevant hashtags."""
        hashtag_pattern = r'#(\w+)'
        matches = re.findall(hashtag_pattern, message)
        
        if matches:
            return matches[:5]
        
        keywords = {
            "ai": "AI",
            "automation": "Automation",
            "productivity": "Productivity",
            "business": "Business",
            "tech": "Technology"
        }
        
        message_lower = message.lower()
        found = [tag for word, tag in keywords.items() if word in message_lower]
        
        return found[:3] if found else ["AI", "Automation", "Productivity"]


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print(__doc__)
        print("\n" + "="*60)
        print("Examples:")
        print('  qwen-employee "Send email to john@example.com about meeting"')
        print('  qwen-employee "Post on LinkedIn about our new product"')
        print('  qwen-employee "What tasks are pending?"')
        print('  qwen-employee "Show status"')
        sys.exit(1)
    
    vault_path = Path(__file__).parent.parent
    employee = AIEmployeeChat(str(vault_path))
    message = " ".join(sys.argv[1:])
    response = employee.process_command(message)
    
    print("\n" + "="*60)
    print("AI EMPLOYEE RESPONSE")
    print("="*60)
    print()
    print(response)
    print()
    print("="*60)


if __name__ == "__main__":
    main()
