# AI Employee - Silver Tier ✅

**Tagline:** *Your life and business on autopilot. Local-first, agent-driven, human-in-the-loop.*

This is a **Silver Tier** implementation of the Personal AI Employee from Hackathon 0. It provides **complete email automation** with Gmail integration, autonomous task management, and human-in-the-loop approvals.

---

## What This Does

The AI Employee Silver Tier:
- ✅ **Gmail Integration** - Automatically detects and processes emails
- ✅ **Smart Suggestions** - AI-generated action items based on email content
- ✅ **Email Reply Automation** - Drafts and sends replies with approval
- ✅ **Email MCP Server** - Full Gmail API integration for sending emails
- ✅ **Autonomous Processing** - Auto Executor runs every 5 minutes
- ✅ **Human-in-the-Loop** - All outgoing emails require your approval
- ✅ **Audit Logging** - Complete trail of all actions
- ✅ **Dashboard Updates** - Real-time status tracking

**Silver Tier Features:**
- Gmail Watcher (every 2 minutes)
- Auto Executor with Qwen Code (every 5 minutes)
- Approval Workflow (Pending → Approved → Sent)
- Email Sending via Gmail API
- Smart suggestions and notes
- Complete documentation

**Still Bronze (Optional Upgrades):**
- File system monitoring (can add Gmail/WhatsApp)
- WhatsApp integration (not implemented yet)
- LinkedIn/Twitter auto-posting (not implemented yet)

---

## Quick Start

### 📧 Test Email Automation (15 minutes)

**Want to test the complete email workflow? Follow these steps:**

```bash
# 1. Send yourself an email
# To: sc3078745@gmail.com
# Subject: Test Email Automation
# Body: Please reply to this email
# ⚠️ Don't open/read the email after sending!

# 2. Run Gmail Watcher (detects email)
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python gmail_watcher.py --once

# 3. Add your reply instructions
notepad ..\Needs_Action\email\EMAIL_*.md
# In "User Notes Section" add: "Send a reply confirming receipt"

# 4. Run Auto Executor (processes email)
python auto_executor.py --once

# 5. Check approval request created
cd ..
dir Pending_Approval\
# You should see: APPROVAL_email_reply_*.md

# 6. Approve the email
move Pending_Approval\APPROVAL_*.md Approved\

# 7. Run Approval Processor (sends email)
cd scripts
python approval_processor.py --once

# 8. Verify email sent
# Check your Gmail Sent folder!
```

**For complete testing guide, see:** [`EMAIL_AUTOMATION_WORKFLOW.md`](EMAIL_AUTOMATION_WORKFLOW.md)

---

### Prerequisites

Ensure you have installed:
- [ ] Python 3.13 or higher
- [ ] Qwen Code (or access to Qwen web interface)
- [ ] Obsidian v1.10.6+ (free)

### Setup (15 minutes)

1. **Open vault in Obsidian**
   ```
   File → Open Folder → Select AI_Employee_Vault
   ```

2. **Verify folder structure**
   ```
   AI_Employee_Vault/
   ├── Inbox/              ← Drop files here
   ├── Needs_Action/       ← Pending items
   ├── Done/               ← Completed items
   ├── Plans/              ← Execution plans
   ├── Pending_Approval/   ← Awaiting review
   ├── Approved/           ← Ready to execute
   ├── Rejected/           ← Declined actions
   ├── Logs/               ← Audit logs
   ├── Invoices/           ← Generated invoices
   ├── Accounting/         ← Financial records
   ├── Briefings/          ← CEO briefings
   ├── Templates/          ← Reusable templates
   ├── Dashboard.md        ← Real-time status
   ├── Company_Handbook.md ← Rules
   └── Business_Goals.md   ← Business objectives
   ```

3. **Test the File System Watcher**
   ```bash
   cd AI_Employee_Vault/scripts
   python filesystem_watcher.py ..
   ```
   
   Keep this running in a terminal window.

4. **Drop a test file**
   - Create a text file with any content
   - Drop it in the `Inbox` folder
   - Watch it move to `Needs_Action` with a metadata file

5. **Run the Orchestrator**
   ```bash
   python orchestrator.py ..
   ```
   
   This creates a task file for Claude to process.

6. **Trigger Claude Code**
   ```bash
   cd ..
   claude "Process all files in Needs_Action folder according to Company Handbook"
   ```

---

## Usage

### Processing Files

1. **Drop a file in Inbox**
   - Any file type supported (txt, pdf, docx, images, etc.)
   - File automatically moved to Needs_Action
   - Metadata file created with processing instructions

2. **Orchestrator detects pending items**
   - Run orchestrator manually or on schedule
   - Creates task file for Qwen Code

3. **Qwen Code processes items**
   - Reads file content
   - Creates Plan.md for multi-step tasks
   - Requests approval for sensitive actions
   - Moves completed items to Done

### Approval Workflow

When Qwen needs approval:

1. File created in `Pending_Approval/`
2. Review the file content
3. **To Approve:** Move file to `Approved/` folder
4. **To Reject:** Move file to `Rejected/` folder
5. Qwen executes approved actions automatically

### Dashboard

Open `Dashboard.md` in Obsidian to see:
- Pending task count
- Recent activity log
- Alerts and notifications
- Quick links to folders

---

## Agent Skills

All AI functionality is implemented as [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview):

| Skill | Purpose |
|-------|---------|
| `read_vault_file` | Read any file from vault |
| `write_vault_file` | Create/update files |
| `move_vault_file` | Move files between folders |
| `list_vault_folder` | List folder contents |
| `create_action_plan` | Create execution plans |
| `request_human_approval` | Request human review |
| `update_dashboard` | Update status dashboard |
| `log_action` | Audit logging |

See `skills/SKILL.md` for full documentation.

---

## Configuration

### Environment Variables (Optional)

Create a `.env` file in the vault root:

```bash
# .env - NEVER commit to version control
DRY_RUN=true              # Set to false for production
LOG_LEVEL=INFO            # DEBUG, INFO, WARNING, ERROR
CHECK_INTERVAL=10         # Seconds between watcher checks
```

### Orchestrator Options

```bash
# Run once (check and exit)
python orchestrator.py ..

# Run continuously (check every 60 seconds)
python orchestrator.py .. --continuous

# Custom check interval
python orchestrator.py .. --continuous --interval 30

# Show help
python orchestrator.py --help
```

### Watcher Options

```bash
# Watch vault (default: 10 second interval)
python filesystem_watcher.py ..

# Custom interval
python filesystem_watcher.py .. 30

# Run in background (Linux/Mac)
nohup python filesystem_watcher.py .. &
```

---

## Scheduled Operations

### Windows Task Scheduler

Run orchestrator every hour:

1. Open Task Scheduler
2. Create Basic Task
3. Trigger: Daily, repeat every 1 hour
4. Action: Start a program
   - Program: `python.exe`
   - Arguments: `orchestrator.py "C:\path\to\AI_Employee_Vault"`
   - Start in: `C:\path\to\AI_Employee_Vault\scripts`

### Mac/Linux Cron

Add to crontab (`crontab -e`):

```bash
# Run orchestrator every hour
0 * * * * cd /path/to/AI_Employee_Vault/scripts && python orchestrator.py ..

# Run every 15 minutes
*/15 * * * * cd /path/to/AI_Employee_Vault/scripts && python orchestrator.py ..
```

---

## Testing

### Test File System Watcher

```bash
# Start watcher
cd AI_Employee_Vault/scripts
python filesystem_watcher.py ..

# In another terminal, drop a file
echo "Test content" > ../Inbox/test.txt

# Check Needs_Action folder
ls ../Needs_Action/
# Should see: test.txt and FILE_test.md
```

### Test Orchestrator

```bash
# Drop a test file
echo "Process this request" > ../Inbox/request.txt

# Wait 10 seconds for watcher to process

# Run orchestrator
python orchestrator.py ..

# Check for task file
ls ..
# Should see: current_task.md
```

### Test Claude Code

```bash
# Create a simple test file
echo "Read this file and summarize it" > ../Needs_Action/FILE_test.md

# Trigger Claude
cd ..
claude "Read FILE_test.md and create a summary in Done folder"
```

---

## Troubleshooting

### Watcher Not Detecting Files

**Problem:** Files dropped in Inbox not moving to Needs_Action

**Solutions:**
1. Check watcher is running: `ps aux | grep filesystem_watcher`
2. Check logs: `cat logs/filesystem_watcher.log`
3. Verify folder permissions
4. Restart watcher script

### Orchestrator Not Creating Tasks

**Problem:** No task file created

**Solutions:**
1. Check Needs_Action folder has .md files
2. Run with verbose logging: `python orchestrator.py .. --verbose`
3. Check logs: `cat logs/orchestrator.log`
4. Verify vault path is correct

### Claude Code Not Processing

**Problem:** Claude doesn't process files

**Solutions:**
1. Ensure Claude Code is installed: `claude --version`
2. Check current_task.md exists in vault root
3. Manually trigger: `claude "Process current_task.md"`
4. Review Company_Handbook.md for rules

### Permission Errors

**Problem:** Can't write to folders

**Solutions:**
1. Run as administrator (Windows) or use sudo (Linux/Mac)
2. Check folder permissions: `ls -la`
3. Ensure all folders exist
4. Restart scripts

---

## Security

### Best Practices

1. **Never commit .env files** - Add to .gitignore
2. **Review all approvals** - Don't auto-approve in Bronze Tier
3. **Check logs daily** - Review Logs/YYYY-MM-DD.json
4. **Rotate credentials** - If using APIs in future tiers
5. **Backup vault regularly** - Use Git or cloud sync

### Audit Logs

All actions logged to `Logs/YYYY-MM-DD.json`:

```json
{
  "timestamp": "2026-02-28T10:30:00",
  "action_type": "file_process",
  "actor": "claude_code",
  "details": "Processed FILE_test.md",
  "status": "success",
  "tier": "bronze"
}
```

Review logs weekly for unusual activity.

---

## Upgrading to Silver Tier

To add more capabilities:

1. **Add Gmail Watcher** - Monitor Gmail API for new emails
2. **Add MCP Server** - Enable sending emails automatically
3. **Add Scheduling** - Cron/Task Scheduler for automated runs
4. **Add LinkedIn** - Auto-post to generate leads
5. **Enhance Plans** - Multi-step reasoning loops

See main hackathon document for Silver Tier requirements.

---

## Project Structure

```
AI_Employee_Vault/
├── Inbox/                    # Drop files here
├── Needs_Action/             # Items to process
├── Done/                     # Completed items
├── Plans/                    # Execution plans
├── Pending_Approval/         # Awaiting approval
├── Approved/                 # Ready to execute
├── Rejected/                 # Declined actions
├── Logs/                     # Audit logs
├── Invoices/                 # Generated invoices
├── Accounting/               # Financial records
├── Briefings/                # CEO briefings
├── Templates/                # Reusable templates
├── scripts/
│   ├── filesystem_watcher.py # File monitor
│   └── orchestrator.py       # Task orchestrator
├── skills/
│   └── SKILL.md              # Agent Skills docs (9 skills)
├── Dashboard.md              # Real-time status
├── Company_Handbook.md       # Rules & guidelines
├── Business_Goals.md         # Business objectives
├── README.md                 # This file
├── BRONZE_COMPLETE.md        # Completion checklist
└── test_file.md              # Test file
```

---

## Learning Resources

- [Claude Code Documentation](https://claude.com/product/claude-code)
- [Obsidian Help](https://help.obsidian.md)
- [Agent Skills Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Hackathon 0 Main Document](../Personal%20AI%20Employee%20Hackathon%200_%20Building%20Autonomous%20FTEs%20in%202026.md)

---

## Support

### Wednesday Research Meetings

- **When:** Every Wednesday at 10:00 PM
- **Zoom:** [Join Link](https://us06web.zoom.us/j/87188707642?pwd=a9XloCsinvn1JzICbPc2YGUvWTbOTr.1)
- **Meeting ID:** 871 8870 7642
- **Passcode:** 744832

### YouTube Backup

[Panaversity Channel](https://www.youtube.com/@panaversity)

---

## Version

- **Tier:** Bronze
- **Version:** 0.1
- **Date:** 2026-02-28
- **Status:** Foundation (Minimum Viable Deliverable)

---

## Checklist

Before considering Bronze Tier complete:

- [x] Obsidian vault with Dashboard.md and Company_Handbook.md
- [x] One working Watcher script (File System)
- [x] Claude Code can read/write to vault
- [x] Basic folder structure: /Inbox, /Needs_Action, /Done
- [x] All AI functionality implemented as Agent Skills

---

*Built for Personal AI Employee Hackathon 0 - Building Autonomous FTEs in 2026*
