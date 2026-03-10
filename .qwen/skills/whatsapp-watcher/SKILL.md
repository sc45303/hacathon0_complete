---
name: whatsapp-watcher
description: |
  Monitor WhatsApp Web for new messages containing urgent keywords.
  Uses Playwright to automate WhatsApp Web and extract messages.
  Creates action files in the Obsidian vault Needs_Action folder.
  Requires existing browsing-with-playwright skill infrastructure.
---

# WhatsApp Watcher Skill

Monitor WhatsApp Web for urgent messages and create actionable files.

## Prerequisites

1. Playwright installed: `pip install playwright`
2. Browsers installed: `playwright install`
3. WhatsApp Web account (phone with WhatsApp)
4. Existing `browsing-with-playwright` skill setup

## Installation

```bash
# Install Playwright
pip install playwright

# Install browsers
playwright install chromium
```

## Configuration

Session storage location:
```
cache/whatsapp_session/    # Persistent browser session
```

Priority keywords (configurable):
- `urgent`
- `asap`
- `invoice`
- `payment`
- `help`
- `deadline`

## Usage

### Start WhatsApp Watcher

```bash
# Navigate to scripts folder
cd AI_Employee_Vault/scripts

# Start the watcher
python whatsapp_watcher.py
```

### First Time Setup

On first run, you'll need to scan the QR code:

1. Run: `python whatsapp_watcher.py --login`
2. Open WhatsApp on your phone
3. Go to Settings > Linked Devices
4. Scan the QR code shown in terminal/browser

### Manual Trigger

```bash
# Run once to check for messages
python whatsapp_watcher.py --once
```

## How It Works

1. **Launches WhatsApp Web** using Playwright with persistent session
2. **Monitors chat list** for unread messages every 30 seconds
3. **Filters by keywords** (urgent, invoice, payment, etc.)
4. **Creates action files** in `Needs_Action/whatsapp/` folder
5. **Logs all actions** for audit trail

## Action File Format

Each message creates a Markdown file:

```markdown
---
type: whatsapp
from: +1234567890
chat_name: Client A
received: 2026-03-01T10:30:00Z
priority: high
status: pending
keywords: [invoice, payment]
---

## Message Content

Hi, can you send me the invoice for last month?

## Suggested Actions

- [ ] Reply to sender
- [ ] Create and send invoice
- [ ] Mark as processed

## Notes

_Add your notes here_
```

## File Locations

| Location | Purpose |
|----------|---------|
| `Needs_Action/whatsapp/` | New message action files |
| `cache/whatsapp_session/` | Persistent browser session |
| `Logs/whatsapp_watcher.log` | Watcher activity logs |
| `Logs/YYYY-MM-DD.json` | Audit logs |

## Integration with Orchestrator

```
WhatsApp Watcher → Needs_Action/whatsapp/ → Orchestrator → Qwen Code → Action
```

## Running Modes

### Headless Mode (Default)
Runs in background without visible browser:

```bash
python whatsapp_watcher.py --headless
```

### Visible Mode
Shows browser window (useful for debugging):

```bash
python whatsapp_watcher.py --no-headless
```

### Login Mode
Force QR code scan for new session:

```bash
python whatsapp_watcher.py --login
```

## Error Handling

| Error | Solution |
|-------|----------|
| QR code expired | Re-run with --login flag |
| Session not found | Run --login to create new session |
| WhatsApp Web loading failed | Check internet connection |
| No messages detected | Verify WhatsApp Web is loaded |
| Browser crashes | Delete cache/whatsapp_session/ and re-login |

## Testing

```bash
# Test Playwright connection
python -c "from whatsapp_watcher import WhatsAppWatcher; w = WhatsAppWatcher('..'); w.test_browser()"

# Run diagnostic
python whatsapp_watcher.py --diagnostic
```

## Stop Watcher

```bash
# Press Ctrl+C in terminal
# Browser will close automatically
```

## Troubleshooting

### Watcher not detecting messages
1. Check logs: `type Logs\whatsapp_watcher.log`
2. Verify session exists in `cache/whatsapp_session/`
3. Ensure WhatsApp Web is loaded properly

### QR code not showing
1. Delete session: `rmdir /s /q cache\whatsapp_session`
2. Re-run with --login flag

### Messages always high priority
1. Review keywords in script
2. Adjust PRIORITY_KEYWORDS list

## Security Notes

- **NEVER** commit session data to git
- Session contains authenticated WhatsApp state
- Keep phone nearby for QR code scans
- Log out from WhatsApp Web when not in use

## Performance Considerations

- Check interval: 30 seconds (default)
- Browser runs in headless mode
- Session persists across restarts
- Memory usage: ~200MB while running

## Example Output

```
[2026-03-01 10:30:15] INFO: Starting WhatsAppWatcher
[2026-03-01 10:30:16] INFO: Loading existing session
[2026-03-01 10:30:18] INFO: WhatsApp Web loaded successfully
[2026-03-01 10:30:20] INFO: Found 2 unread messages
[2026-03-01 10:30:21] INFO: Created action file: Needs_Action/whatsapp/WA_1234567890.md
[2026-03-01 10:30:22] INFO: Sleeping for 30 seconds
```

## Related Skills

- `browsing-with-playwright` - Core Playwright infrastructure
- `email-mcp` - Send email replies to WhatsApp contacts
- `approval-workflow` - Handle approval requests

## Limitations

- WhatsApp Web must remain accessible
- Some WhatsApp accounts may have automation restrictions
- Multi-device beta may have compatibility issues
- Not suitable for WhatsApp Business API (use official API instead)

---

*Silver Tier Skill - WhatsApp Integration*
*Uses Playwright for WhatsApp Web automation*
