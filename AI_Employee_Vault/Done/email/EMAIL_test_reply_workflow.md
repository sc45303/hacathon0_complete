---
type: email
from: test@example.com
to: You
subject: TEST: Please Reply to This Email
received: 2026-03-03T15:00:00
priority: high
status: pending
gmail_id: test_manual_reply
---

## Email Content

**THIS IS A TEST EMAIL FOR REPLY WORKFLOW**

Please reply to this email with a test response.

This email is specifically for testing the AI Employee's email reply and approval workflow.

Expected actions:
1. Draft a reply
2. Create approval request
3. Wait for human approval
4. Send email after approval

Thanks!

## Suggested Actions

- [ ] Reply to sender with test response
- [ ] Create approval request for sending
- [ ] Wait for human approval

## Notes

**TEST EMAIL** - This is for testing the approval workflow. The AI should:
1. Read this email
2. Draft a reply
3. Create an approval request in Pending_Approval/ folder
4. Wait for human to move it to Approved/
5. Then send the email (requires Email MCP server)
