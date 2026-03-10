---
name: gmail-watcher
description: |
  Monitor Gmail for new important emails and create action files in the Obsidian vault.
  Uses Gmail API to fetch unread/important messages and converts them to Markdown files
  in the Needs_Action folder for processing by the AI Employee.
---

# Gmail Watcher Skill

Monitor Gmail inbox and create actionable files for new important emails.

## Prerequisites

1. Gmail API credentials in `credentials/gmail_credentials.json`
2. OAuth token in `credentials/gmail_token.json`
3. Python 3.13+ with required packages

## Installation

```bash
# Install required packages
pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client
```

## Configuration

Credentials location:
```
C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\credentials\
├── gmail_credentials.json    # OAuth client credentials
└── gmail_token.json          # Authorized user token
```

## Usage

### Start Gmail Watcher

```bash
# Navigate to scripts folder
cd AI_Employee_Vault/scripts

# Start the watcher
python gmail_watcher.py
```

### Manual Trigger

```bash
# Run once to check for new emails
python gmail_watcher.py --once
```

## How It Works

1. **Connects to Gmail API** using OAuth 2.0 credentials
2. **Searches for unread, important emails** every 2 minutes
3. **Creates action files** in `Needs_Action/email/` folder
4. **Marks emails as processed** to avoid duplicates
5. **Logs all actions** for audit trail

## Action File Format

Each email creates a Markdown file:

```markdown
---
type: email
from: sender@example.com
subject: Invoice Request - Client A
received: 2026-03-01T10:30:00Z
priority: high
status: pending
gmail_id: 18e4b1234567890
---

## Email Content

Hi,

Could you please send me the invoice for project X?

Thanks,
Client A

## Suggested Actions

- [ ] Reply to sender
- [ ] Create invoice
- [ ] Forward to accounting
```

## File Locations

| Location | Purpose |
|----------|---------|
| `Needs_Action/email/` | New email action files |
| `Logs/gmail_watcher.log` | Watcher activity logs |
| `Logs/YYYY-MM-DD.json` | Audit logs |

## Integration with Orchestrator

The orchestrator automatically picks up email files:

```
Gmail Watcher → Needs_Action/email/ → Orchestrator → Qwen Code → Action
```

## Priority Keywords

Emails are flagged as high priority if subject/body contains:

- `urgent`
- `asap`
- `invoice`
- `payment`
- `deadline`
- `important`

## Error Handling

| Error | Solution |
|-------|----------|
| Token expired | Re-run OAuth flow to refresh token |
| API quota exceeded | Wait 24 hours or increase quota |
| Credentials invalid | Verify gmail_credentials.json |
| Network error | Check internet connection |

## Testing

```bash
# Test Gmail connection
python -c "from gmail_watcher import GmailWatcher; w = GmailWatcher('..'); w.test_connection()"

# Run diagnostic
python gmail_watcher.py --diagnostic
```

## Stop Watcher

```bash
# Press Ctrl+C in terminal
# Or kill process
taskkill /F /IM python.exe
```

## Troubleshooting

### Watcher not detecting emails
1. Check logs: `type Logs\gmail_watcher.log`
2. Verify credentials exist
3. Test API connection manually

### Duplicate emails processed
1. Check processed_ids cache
2. Clear cache if needed: delete `cache/processed_emails.json`

### Emails not marked as read
1. Verify Gmail API permissions include `gmail.modify`
2. Check token has proper scopes

## Security Notes

- **NEVER** commit credentials or tokens to git
- Store tokens in secure location
- Rotate credentials monthly
- Use app-specific passwords if 2FA enabled

## Example Output

```
[2026-03-01 10:30:15] INFO: Starting GmailWatcher
[2026-03-01 10:30:16] INFO: Found 3 unread emails
[2026-03-01 10:30:17] INFO: Created action file: Needs_Action/email/EMAIL_18e4b1234567890.md
[2026-03-01 10:30:18] INFO: Created action file: Needs_Action/email/EMAIL_18e4b1234567891.md
[2026-03-01 10:30:19] INFO: Created action file: Needs_Action/email/EMAIL_18e4b1234567892.md
[2026-03-01 10:30:20] INFO: Sleeping for 120 seconds
```

## Related Skills

- `email-mcp` - Send emails via Gmail API
- `approval-workflow` - Handle approval requests
- `browsing-with-playwright` - Web automation fallback

---

*Silver Tier Skill - Gmail Integration*
