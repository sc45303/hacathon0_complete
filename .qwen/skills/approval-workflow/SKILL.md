---
name: approval-workflow
description: |
  Human-in-the-loop approval workflow for sensitive actions.
  Monitors Pending_Approval and Approved folders, processes approval requests,
  and triggers actions after human approval. Supports payments, emails,
  social media posts, and file operations.
---

# Approval Workflow Skill

Human-in-the-loop approval system for sensitive AI actions.

## Overview

This skill implements a file-based approval workflow where the AI Employee:
1. Creates approval request files for sensitive actions
2. Waits for human to move file to Approved/ or Rejected/
3. Processes approved actions automatically
4. Logs all decisions for audit trail

## Approval Thresholds

| Action Category | Auto-Approve | Require Approval |
|-----------------|--------------|------------------|
| Email replies | Known contacts | New contacts, bulk sends |
| Payments | < $50 recurring | All new payees, > $100 |
| Social media | Scheduled posts | Replies, DMs, sensitive topics |
| File operations | Create, read | Delete, move outside vault |
| API calls | Read-only | Write/delete operations |

## Usage

### Start Approval Processor

```bash
# Navigate to scripts folder
cd AI_Employee_Vault/scripts

# Start the processor
python approval_processor.py
```

### Manual Check

```bash
# Check for pending approvals
python approval_processor.py --check
```

### Process Approved Files

```bash
# Process all approved files
python approval_processor.py --process
```

## How It Works

### 1. AI Creates Approval Request

When AI detects a sensitive action needed:

```markdown
---
type: approval_request
action: payment
amount: 500.00
recipient: Client A
reason: Invoice #1234 payment
created: 2026-03-01T10:30:00Z
expires: 2026-03-02T10:30:00Z
status: pending
---

## Payment Details

- **Amount**: $500.00
- **To**: Client A (Bank: XXXX1234)
- **Reference**: Invoice #1234

## To Approve

Move this file to /Approved folder.

## To Reject

Move this file to /Rejected folder.

## Questions

Add comments below for clarification.
```

### 2. Human Reviews and Acts

User moves file to:
- `Approved/` → Action will be executed
- `Rejected/` → Action will be discarded
- Add comments for questions

### 3. Processor Executes Action

Approval processor detects file movement and:
- Executes the approved action
- Logs the decision
- Moves to Done/ or keeps in Rejected/

## File Locations

| Location | Purpose |
|----------|---------|
| `Pending_Approval/` | Awaiting human decision |
| `Approved/` | Ready for execution |
| `Rejected/` | Declined actions |
| `Logs/approval_processor.log` | Activity logs |
| `Logs/YYYY-MM-DD.json` | Audit logs |

## Approval Request Types

### Payment Approval

```markdown
---
type: approval_request
action: payment
amount: 500.00
recipient: Client A
reason: Invoice #1234
created: 2026-03-01T10:30:00Z
status: pending
---

## Details

[Full payment context]
```

### Email Approval

```markdown
---
type: approval_request
action: email_send
to: client@example.com
subject: Invoice #1234
created: 2026-03-01T10:30:00Z
status: pending
---

## Email Content

[Full email body]
```

### Social Media Approval

```markdown
---
type: approval_request
action: social_post
platform: LinkedIn
content: [Post content]
created: 2026-03-01T10:30:00Z
status: pending
---

## Post Preview

[Formatted post]
```

### File Operation Approval

```markdown
---
type: approval_request
action: file_delete
file: path/to/file.txt
reason: Cleanup
created: 2026-03-01T10:30:00Z
status: pending
---

## Details

[Why this file should be deleted]
```

## Integration with Other Skills

```
┌─────────────────┐
│  AI Employee    │
│  (Qwen Code)    │
└────────┬────────┘
         │ Detects sensitive action
         ▼
┌─────────────────┐
│  Create         │
│  Approval File  │
└────────┬────────┘
         │ File in Pending_Approval/
         ▼
┌─────────────────┐
│  Human Reviews  │
│  & Moves File   │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌─────────┐ ┌──────────┐
│Approved/│ │Rejected/ │
└────┬────┘ └────┬─────┘
     │           │
     ▼           ▼
┌─────────┐ ┌──────────┐
│ Execute │ │ Log &    │
│ Action  │ │ Archive  │
└─────────┘ └──────────┘
```

## Error Handling

| Error | Solution |
|-------|----------|
| File not found | Check folder paths |
| Invalid YAML frontmatter | Verify file format |
| Action execution failed | Check logs for details |
| Expired approval | Create new approval request |

## Testing

```bash
# Test approval processor
python approval_processor.py --test

# Check pending approvals
python approval_processor.py --check

# Simulate approval
python approval_processor.py --simulate
```

## Security Features

### Expiration

Approvals expire after 24 hours by default:
- Prevents stale approvals from executing
- Forces re-confirmation for delayed actions

### Audit Trail

All approvals are logged:
- Who approved (file movement detected)
- When approved (timestamp)
- What was approved (action details)
- Result (success/failure)

### Single-Writer Rule

Only one agent can claim an approval:
- Prevents duplicate execution
- File movement = claim

## Example Output

```
[2026-03-01 10:30:15] INFO: Starting Approval Processor
[2026-03-01 10:30:16] INFO: Monitoring Pending_Approval/ and Approved/
[2026-03-01 10:35:00] INFO: Detected approved file: Approved/PAYMENT_Client_A.md
[2026-03-01 10:35:01] INFO: Executing payment action
[2026-03-01 10:35:05] INFO: Payment successful: $500.00 to Client A
[2026-03-01 10:35:06] INFO: Archived to Done/approvals/
[2026-03-01 10:35:07] INFO: Audit log updated
```

## Related Skills

- `email-mcp` - Execute email sends
- `linkedin-auto-post` - Execute social posts
- `twitter-x-post` - Execute tweets
- `plan-generator` - Create action plans

## Approval Processor Modes

### Continuous Mode (Default)

Monitors folders continuously:

```bash
python approval_processor.py
```

### Once Mode

Single check and exit:

```bash
python approval_processor.py --once
```

### Dry Run Mode

Test without executing:

```bash
python approval_processor.py --dry-run
```

## Best Practices

### For Humans

1. **Review daily**: Check Pending_Approval at least once daily
2. **Add comments**: Ask questions in file comments
3. **Move promptly**: Don't leave approvals pending > 24h
4. **Check logs**: Review executed actions weekly

### For AI Agents

1. **Clear justification**: Explain why action is needed
2. **Complete info**: Include all relevant details
3. **Respect thresholds**: Don't bypass approval requirements
4. **Log everything**: Create audit trail entries

## Troubleshooting

### Approvals not being processed
1. Check processor is running
2. Verify file is in Approved/ folder
3. Check logs for errors

### File format errors
1. Verify YAML frontmatter is valid
2. Check required fields are present
3. Ensure no syntax errors in content

### Actions failing
1. Check action type is supported
2. Verify credentials/permissions
3. Review action-specific logs

---

*Silver Tier Skill - Human-in-the-Loop Approval Workflow*
*Ensures human oversight for sensitive AI actions*
