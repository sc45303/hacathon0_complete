"""
TASK CREATOR - Easy way to give tasks to Qwen

Usage:
    python task_creator.py email "to@example.com" "Subject" "Message body"
    python task_creator.py linkedin "Post content here"
    python task_creator.py task "Any task description"
"""

import sys
import json
from pathlib import Path
from datetime import datetime


def create_email_task(to: str, subject: str, body: str):
    """Create an email task in Inbox."""
    vault_path = Path(__file__).parent.parent
    inbox_dir = vault_path / "Inbox"
    inbox_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().isoformat()
    task_id = f"EMAIL_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    task_content = f"""---
type: email
task_id: {task_id}
created: {timestamp}
to: {to}
subject: {subject}
priority: medium
status: new
---

# Send Email

## Recipient
{to}

## Subject
{subject}

## Message

{body}

---
## Instructions
1. Create email draft
2. Request approval
3. Send after approval
"""
    
    filename = f"{task_id}.md"
    filepath = inbox_dir / filename
    filepath.write_text(task_content, encoding="utf-8")
    
    print(f"✅ Email task created: Inbox/{filename}")
    print(f"   To: {to}")
    print(f"   Subject: {subject}")
    print(f"\nQwen will process this within 30 seconds.")
    print(f"To approve: Move the draft from Pending_Approval/ to Approved/")


def create_linkedin_task(content: str, post_type: str = "general"):
    """Create a LinkedIn post task in Inbox."""
    vault_path = Path(__file__).parent.parent
    inbox_dir = vault_path / "Inbox"
    inbox_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().isoformat()
    task_id = f"LINKEDIN_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    task_content = f"""---
type: social_media
task_id: {task_id}
created: {timestamp}
post_type: {post_type}
priority: medium
status: new
---

# Create LinkedIn Post

## Content

{content}

---
## Instructions
1. Generate LinkedIn post with hashtags
2. Create approval request
3. Post after approval
"""
    
    filename = f"{task_id}.md"
    filepath = inbox_dir / filename
    filepath.write_text(task_content, encoding="utf-8")
    
    print(f"✅ LinkedIn task created: Inbox/{filename}")
    print(f"   Type: {post_type}")
    print(f"\nQwen will process this within 30 seconds.")
    print(f"To approve: Move the draft from Pending_Approval/ to Approved/")


def create_general_task(description: str, priority: str = "medium"):
    """Create a general task in Inbox."""
    vault_path = Path(__file__).parent.parent
    inbox_dir = vault_path / "Inbox"
    inbox_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().isoformat()
    task_id = f"TASK_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    task_content = f"""---
type: general
task_id: {task_id}
created: {timestamp}
priority: {priority}
status: new
---

# Task: {description[:50]}

## Description

{description}

---
## Instructions
1. Analyze task
2. Create action plan
3. Execute or request approval
"""
    
    filename = f"{task_id}.md"
    filepath = inbox_dir / filename
    filepath.write_text(task_content, encoding="utf-8")
    
    print(f"✅ Task created: Inbox/{filename}")
    print(f"   Priority: {priority}")
    print(f"\nQwen will process this within 30 seconds.")


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        print("\nExamples:")
        print("  python task_creator.py email \"to@example.com\" \"Subject\" \"Message\"")
        print("  python linkedin_poster.py \"Post content here\"")
        print("  python task_creator.py task \"Clean up old files\"")
        sys.exit(1)
    
    action = sys.argv[1].lower()
    
    if action == "email":
        if len(sys.argv) < 5:
            print("Usage: python task_creator.py email \"to@example.com\" \"Subject\" \"Message\"")
            sys.exit(1)
        create_email_task(sys.argv[2], sys.argv[3], sys.argv[4])
    
    elif action == "linkedin":
        if len(sys.argv) < 3:
            print("Usage: python task_creator.py linkedin \"Post content\"")
            sys.exit(1)
        create_linkedin_task(sys.argv[2])
    
    elif action == "task":
        if len(sys.argv) < 3:
            print("Usage: python task_creator.py task \"Task description\"")
            sys.exit(1)
        create_general_task(sys.argv[2])
    
    else:
        print(f"Unknown action: {action}")
        print("Use: email, linkedin, or task")
        sys.exit(1)


if __name__ == "__main__":
    main()
