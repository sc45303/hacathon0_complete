"""
Test Real Email Sending
Direct test of send_email_via_mcp skill
"""

import sys
from pathlib import Path

# Add scripts directory to path
vault_path = Path(__file__).parent
scripts_path = vault_path / "scripts"
sys.path.insert(0, str(scripts_path))

from qwen_skill_registry import create_skill_registry

print("=" * 60)
print("TESTING REAL EMAIL SENDING")
print("=" * 60)

# Create skill registry
registry = create_skill_registry(str(vault_path))

# Test email details
test_email = {
    "to": "mygamingchanal786@gmail.com",
    "subject": "DIRECT TEST - AI Employee Email",
    "body": """This is a DIRECT test of the real Gmail API integration.

If you receive this email, it means:
1. The send_email_via_mcp skill is working
2. Real Gmail API integration is functional
3. OAuth2 authentication successful
4. AI Employee can send real emails!

Sent from: AI Employee Test Script
Timestamp: 2026-03-08"""
}

print(f"\nSending test email to: {test_email['to']}")
print(f"Subject: {test_email['subject']}")

# Create test draft file
draft_path = vault_path / "Pending_Approval" / "EMAIL_DIRECT_TEST.md"
draft_content = f"""---
type: email_draft
to: {test_email['to']}
subject: {test_email['subject']}
created: 2026-03-08T01:30:00
status: pending_approval
---

# Direct Email Test

## Message Body

{test_email['body']}

---
Move to /Approved/ to send.
"""

draft_path.write_text(draft_content)
print(f"Created draft file: {draft_path.name}")

# Move to Approved (simulate approval)
approved_path = vault_path / "Approved" / "EMAIL_DIRECT_TEST.md"
import shutil
shutil.move(str(draft_path), str(approved_path))
print(f"Moved to Approved/ (simulating approval)")

# Now test the skill
print("\nCalling send_email_via_mcp skill...")
result = registry.send_email_via_mcp(str(f"Approved/EMAIL_DIRECT_TEST.md"))

print(f"\nResult:")
print(f"  Success: {result.get('success')}")
print(f"  Message ID: {result.get('message_id')}")
print(f"  Sent Via: {result.get('sent_via', 'unknown')}")

if result.get('sent_via') == 'real_gmail_api':
    print("\nSUCCESS! Email sent via REAL Gmail API!")
    print("Check your Gmail inbox at: mygamingchanal786@gmail.com")
elif result.get('sent_via', '').startswith('mock'):
    print(f"\nMOCK MODE: {result.get('sent_via')}")
    print("   Email was NOT actually sent.")
    print("   Reason: Check credentials or API availability")
else:
    print(f"\nUnknown result: {result}")

# Move to Done
done_path = vault_path / "Done" / "approvals" / "EMAIL_DIRECT_TEST.md"
done_path.parent.mkdir(parents=True, exist_ok=True)
shutil.move(str(approved_path), str(done_path))
print(f"\nMoved to Done/approvals/")

print("\n" + "=" * 60)
print("TEST COMPLETE")
print("=" * 60)
