---
type: linkedin_request
task_id: LINKEDIN_SILVER_TIER_TEST
created: 2026-03-08T14:30:00
source: qwen-employee-cli
post_type: announcement
priority: high
status: new
hashtags: ['SilverTier', 'AI', 'Automation', 'Hackathon']
---

# LinkedIn Post Request - Silver Tier Test

**User Command:** Post on LinkedIn about AI Employee completing Silver Tier workflow

**Post Details:**
- Content: AI Employee automation system completing Silver Tier workflow
- Hashtags: #SilverTier #AI #Automation #Hackathon
- Type: announcement

---

## AI Employee Workflow Instructions

1. ✅ Qwen Reasoning Loop reads from Inbox/
2. ✅ Creates Plan.md in Plans/ folder
3. ✅ Moves file to Needs_Action/email/
4. ✅ Creates LinkedIn post draft in Pending_Approval/
5. ⏳ Waiting for human approval (move to Approved/)
6. ⏳ Execute via MCP (post_to_linkedin_via_mcp skill)
7. ⏳ Log action in Logs/
8. ⏳ Move to Done/social/linkedin/
9. ⏳ Update Dashboard.md

**NOTE:** This tests the COMPLETE Silver Tier workflow!

---
## For Qwen Reasoning Loop

Process this task and create:
1. Plan.md with execution steps
2. LinkedIn post draft in Pending_Approval/
3. Approval request for human review
