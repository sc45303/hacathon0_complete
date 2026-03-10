# Complete Email Automation Workflow Guide

**Status:** ✅ **FULLY IMPLEMENTED** - Ready for Testing  
**Tier:** Silver Tier + Email MCP Integration  
**Last Updated:** 2026-03-03

---

## 🎯 Complete Workflow Overview

This guide explains the **complete end-to-end email automation workflow** for the AI Employee system.

### The Complete Flow:

```
1. Email arrives in Gmail Inbox
   ↓
2. Gmail Watcher detects it (every 2 minutes)
   ↓
3. Creates EMAIL_<id>.md file in Needs_Action/email/
   - With smart suggestions based on content
   - With Notes section for user instructions
   ↓
4. Auto Executor runs (every 5 minutes)
   ↓
5. Orchestrator creates current_task.md
   ↓
6. Plan Generator analyzes task complexity
   ↓
7. Qwen Code processes the email
   - Reads email content
   - Reads user notes/instructions
   - Creates execution plan if complex
   ↓
8. If email requires reply:
   - Qwen drafts reply
   - Approval Creator creates approval request
   - File moves to Pending_Approval/
   ↓
9. Human reviews approval request
   - Reads draft reply
   - Moves file to Approved/ OR Rejected/
   ↓
10. Approval Processor executes
    - If Approved: Sends email via Gmail API
    - If Rejected: Archives request
    ↓
11. Task completed
    - Files moved to Done/
    - Dashboard updated
    - Logs created
```

---

## 📁 Folder Structure

```
AI_Employee_Vault/
├── Needs_Action/
│   └── email/
│       └── EMAIL_<gmail_id>.md    # New emails from Gmail Watcher
├── Plans/
│   └── PLAN_<timestamp>_<name>.md # Execution plans from Plan Generator
├── Pending_Approval/
│   └── APPROVAL_<type>_<id>.md    # Approval requests waiting for human
├── Approved/
│   └── *.md                        # Approved actions (moved by human)
├── Rejected/
│   └── *.md                        # Rejected actions (moved by human)
├── Done/
│   ├── email/                      # Processed emails
│   └── approvals/                  # Processed approvals
├── Logs/
│   └── YYYY-MM-DD.json            # Audit logs
├── credentials/
│   ├── gmail_credentials.json      # Gmail OAuth credentials
│   └── gmail_token.json            # Gmail access token
└── mcp-servers/
    └── email-mcp/
        ├── index.js                # Email MCP server
        └── package.json            # Dependencies
```

---

## 🚀 Step-by-Step Testing Guide

### Phase 1: Send Test Email

**From another email account (or same account):**

Send an email to: `sc3078745@gmail.com`

**Subject:** `Important: Class Timing Changed`

**Body:**
```
Dear Student,

This is an important notice that your class timing has changed.

New timing:
- Day: Friday
- Time: 11:00 AM to 1:00 PM
- Location: Same classroom

Please confirm receipt of this email.

Best regards,
GIAIC Administration
```

**⚠️ IMPORTANT:** Do NOT open/read the email after sending (keep it UNREAD)

---

### Phase 2: Gmail Watcher Detects Email

**Wait 2 minutes** OR run manually:

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python gmail_watcher.py --once
```

**Expected Output:**
```
Found 1 new emails
Created action file: EMAIL_<id>.md
```

**Verify file created:**
```bash
cd ..
dir Needs_Action\email\
```

You should see: `EMAIL_<gmail_id>.md`

---

### Phase 3: Review Email File

**Read the created file:**
```bash
type Needs_Action\email\EMAIL_*.md
```

**Expected Content:**
```markdown
---
type: email
from: GIAIC <admin@giaic.com>
to: sc3078745@gmail.com
subject: Important: Class Timing Changed
received: 2026-03-03T15:30:00
priority: high
status: pending
gmail_id: abc123
---

## Email Content

Dear Student,

This is an important notice that your class timing has changed.
...

## Suggested Actions

- [ ] Reply to sender (conversation in progress)
- [ ] Answer the question(s) asked in this email
- [ ] Take required action mentioned in this email
- [ ] Add event to calendar
- [ ] Confirm attendance
- [ ] Archive after processing

## Notes

**Instructions for AI Employee:**
- If this email requires a reply, add your reply instructions below
- If this email needs to be forwarded, specify the recipient
- Add any action items or follow-ups needed

**User Notes Section:**
_Add your notes and instructions here. For example:_
- "Send a reply confirming the meeting time"
- "Forward this to the team and ask for their input"
```

---

### Phase 4: Add Your Reply Instructions

**Edit the email file** and add instructions in the Notes section:

```bash
notepad Needs_Action\email\EMAIL_<id>.md
```

**Add this in the "User Notes Section":**
```
Please send a reply confirming receipt:

"Dear GIAIC Administration,

Thank you for the notification. I have noted the new class timing 
(Friday 11:00 AM to 1:00 PM) and will attend accordingly.

Best regards,
Suhail Khan"
```

Save and close the file.

---

### Phase 5: Run Auto Executor

```bash
cd scripts
python auto_executor.py --once
```

**What happens:**
1. Orchestrator reads files in Needs_Action/
2. Creates `current_task.md` with task description
3. Plan Generator analyzes complexity
4. Qwen Code processes the email
5. Creates execution plan (if complex)
6. Creates approval request (if reply needed)

**Expected Output:**
```
Found 1 files to process
Running orchestrator... ✓
Running plan generator... ✓
Using Qwen Code at: [path]
Task completed successfully
```

---

### Phase 6: Check for Approval Request

```bash
cd ..
dir Pending_Approval\
```

**You should see:**
```
APPROVAL_email_reply_20260303_153000.md
```

**Read the approval request:**
```bash
type Pending_Approval\APPROVAL_*.md
```

**Expected Content:**
```markdown
---
type: approval_request
action: email_send
created: 2026-03-03T15:35:00
expires: 2026-03-04T15:35:00
status: pending
---

# Approval Request: Send Email Reply

## Email Details

**To:** admin@giaic.com  
**Subject:** Re: Important: Class Timing Changed

## Reply Draft

Dear GIAIC Administration,

Thank you for the notification. I have noted the new class timing 
(Friday 11:00 AM to 1:00 PM) and will attend accordingly.

Best regards,
Suhail Khan

## Instructions

### To Approve
1. Review the email draft above
2. **Move this file to the `/Approved` folder**
3. The AI will send the email automatically via Email MCP

### To Reject
1. **Move this file to the `/Rejected` folder**
```

---

### Phase 7: Approve the Email (Human Decision)

**To approve and send:**
```bash
move Pending_Approval\APPROVAL_*.md Approved\
```

**To reject:**
```bash
move Pending_Approval\APPROVAL_*.md Rejected\
```

---

### Phase 8: Run Approval Processor

```bash
cd scripts
python approval_processor.py --once
```

**Expected Output:**
```
Starting Approval Processor
Found 1 approved files to process
Executing action: email_send
Sending email to admin@giaic.com with subject: Re: Important: Class Timing Changed
Email sent successfully. Message ID: abc123
Moved APPROVAL_*.md to Done/approvals/
```

---

### Phase 9: Verify Email Sent

**Check your Gmail Sent folder:**
- Open Gmail
- Go to "Sent" folder
- Find your reply email

**Check logs:**
```bash
type Logs\2026-03-03.json
```

**Expected log entry:**
```json
{
  "timestamp": "2026-03-03T15:40:00",
  "action_type": "email_sent",
  "actor": "approval_processor",
  "target": "admin@giaic.com",
  "parameters": {
    "subject": "Re: Important: Class Timing Changed"
  },
  "result": "success"
}
```

**Check Dashboard:**
```bash
type Dashboard.md
```

**Expected:**
```
## Recent Activity
- [2026-03-03 15:40] Email sent to admin@giaic.com
- [2026-03-03 15:35] Approval request created for email reply
- [2026-03-03 15:30] Email received from GIAIC
```

---

## ✅ Verification Checklist

Use this checklist to verify the complete workflow:

### Gmail Watcher
- [ ] Detects new unread emails
- [ ] Creates EMAIL_*.md files in Needs_Action/email/
- [ ] Includes smart suggestions based on content
- [ ] Includes Notes section for user instructions
- [ ] Logs email received action
- [ ] Caches processed email IDs (no duplicates)

### Auto Executor
- [ ] Detects files in Needs_Action/email/
- [ ] Runs orchestrator successfully
- [ ] Runs plan generator successfully
- [ ] Qwen Code executes with -y flag
- [ ] Creates plans for complex tasks
- [ ] Creates approval requests for email replies
- [ ] Moves files to Done/ after processing

### Approval Workflow
- [ ] Approval requests created in Pending_Approval/
- [ ] Includes draft reply content
- [ ] Includes original email context
- [ ] Includes user instructions
- [ ] Human can approve by moving to Approved/
- [ ] Human can reject by moving to Rejected/
- [ ] Approval processor executes approved actions

### Email Sending
- [ ] Email sent via Gmail API
- [ ] Appears in Gmail Sent folder
- [ ] Reply has correct In-Reply-To headers
- [ ] Logs show "email_sent" action
- [ ] Dashboard updated with activity

### Audit Trail
- [ ] All actions logged in Logs/YYYY-MM-DD.json
- [ ] Logs include timestamps, actors, results
- [ ] Complete audit trail from receive to send

---

## 🔧 Troubleshooting

### Issue: Email not detected by Gmail Watcher

**Possible causes:**
1. Email already read (opened in Gmail)
2. Email in Spam/Promotions folder
3. Gmail Watcher not running

**Solutions:**
```bash
# Mark email as unread in Gmail
# Run diagnostic
python gmail_watcher.py --diagnostic

# Check logs
type logs\gmail_watcher.log
```

---

### Issue: Approval request not created

**Possible causes:**
1. Qwen Code didn't detect reply requirement
2. Plan generator didn't mark as complex
3. Approval creator not running

**Solutions:**
```bash
# Manually check plan
dir Plans\

# Run approval creator manually
cd scripts
python approval_creator.py --once

# Check logs
type logs\approval_creator.log
```

---

### Issue: Email not sent after approval

**Possible causes:**
1. Gmail credentials expired
2. Gmail token needs refresh
3. Email MCP server not found

**Solutions:**
```bash
# Refresh Gmail token
cd scripts
python gmail_watcher.py --diagnostic

# Check credentials exist
dir ..\credentials\

# Check approval processor logs
type logs\approval_processor.log
```

---

### Issue: Qwen Code not found

**Solution:**
```bash
# Install Qwen Code
npm install -g @anthropic-ai/qwen-code

# Verify installation
where qwen
```

---

## 📊 Complete Workflow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    EMAIL AUTOMATION WORKFLOW                 │
└─────────────────────────────────────────────────────────────┘

┌──────────────┐
│  Gmail Inbox │
│  (New Email) │
└──────┬───────┘
       │
       ▼
┌──────────────────────────────┐
│  Gmail Watcher               │
│  - Detects unread email      │
│  - Creates EMAIL_<id>.md     │
│  - Smart suggestions         │
│  - Notes section             │
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│  Needs_Action/email/         │
│  EMAIL_<id>.md file          │
│  - Email content             │
│  - Sender/subject/date       │
│  - User instructions         │
└──────┬───────────────────────┘
       │
       ▼ (Auto Executor - every 5 min)
┌──────────────────────────────┐
│  Orchestrator                │
│  - Creates current_task.md   │
│  - Updates Dashboard         │
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│  Plan Generator              │
│  - Analyzes complexity       │
│  - Creates PLAN_*.md         │
│  - Marks if approval needed  │
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│  Qwen Code                   │
│  - Reads email               │
│  - Reads user instructions   │
│  - Drafts reply              │
│  - Creates plan              │
└──────┬───────────────────────┘
       │
       ▼ (If reply needed)
┌──────────────────────────────┐
│  Approval Creator            │
│  - Creates APPROVAL_*.md     │
│  - Includes draft reply      │
│  - Includes original email   │
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│  Pending_Approval/           │
│  APPROVAL_<type>_<id>.md     │
│  - Draft reply               │
│  - Context                   │
│  - Instructions              │
└──────┬───────────────────────┘
       │
       ▼ (Human decision)
       │
       ├─────────────┬──────────────┐
       │             │              │
       ▼             ▼              ▼
┌──────────┐  ┌──────────┐  ┌──────────┐
│ Approved │  │ Rejected │  │ Comments │
└────┬─────┘  └────┬─────┘  └────┬─────┘
     │             │              │
     ▼             ▼              ▼
┌─────────────────────────────────────┐
│     Approval Processor              │
│  - Executes approved actions        │
│  - Sends email via Gmail API        │
│  - Archives rejected requests       │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│     Task Completed                  │
│  - Email sent                       │
│  - Files moved to Done/             │
│  - Dashboard updated                │
│  - Logs created                     │
└─────────────────────────────────────┘
```

---

## 🎯 Quick Test Commands

### Complete Flow Test (Copy-Paste):

```bash
# 1. Send yourself an email (keep it UNREAD!)

# 2. Run Gmail Watcher
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python gmail_watcher.py --once

# 3. Verify file created
cd ..
dir Needs_Action\email\

# 4. Add your reply instructions (edit the file)
notepad Needs_Action\email\EMAIL_*.md

# 5. Run Auto Executor
cd scripts
python auto_executor.py --once

# 6. Check for approval request
cd ..
dir Pending_Approval\

# 7. Approve the email
move Pending_Approval\APPROVAL_*.md Approved\

# 8. Run Approval Processor
cd scripts
python approval_processor.py --once

# 9. Verify email sent
# Check Gmail Sent folder

# 10. Check logs
cd ..
type Logs\2026-03-03.json
```

---

## 📝 Component Summary

| Component | File | Purpose |
|-----------|------|---------|
| **Gmail Watcher** | `scripts/gmail_watcher.py` | Detects new emails, creates action files |
| **Auto Executor** | `scripts/auto_executor.py` | Orchestrates task execution |
| **Orchestrator** | `scripts/orchestrator.py` | Creates current_task.md |
| **Plan Generator** | `scripts/plan_generator.py` | Creates execution plans |
| **Approval Creator** | `scripts/approval_creator.py` | Creates approval requests |
| **Approval Processor** | `scripts/approval_processor.py` | Executes approved actions |
| **Email MCP** | `mcp-servers/email-mcp/` | Gmail API integration |

---

## 🔐 Security Notes

### Gmail API Permissions

The system uses these Gmail API scopes:
- `gmail.send` - Send emails
- `gmail.compose` - Create drafts
- `gmail.readonly` - Read emails
- `gmail.modify` - Mark as read

### Credential Security

- ✅ Credentials stored in `credentials/` folder
- ✅ OAuth 2.0 token-based authentication
- ✅ Tokens auto-refresh when expired
- ⚠️ **NEVER** commit credentials to Git
- ⚠️ **NEVER** share token files

### Human-in-the-Loop

- ✅ All outgoing emails require approval
- ✅ Approval requests expire after 24 hours
- ✅ Complete audit trail maintained
- ✅ Rejected actions logged and archived

---

## 📊 Expected Results

After complete testing, you should have:

### Files Created:
```
Needs_Action/email/           - Empty (all processed)
Pending_Approval/             - Empty (all approved/rejected)
Done/email/                   - Processed email files
Done/approvals/               - Approval records
Plans/                        - Execution plans
Logs/2026-03-03.json          - Complete audit trail
```

### Gmail:
- ✅ Email received in Inbox
- ✅ Reply email in Sent folder
- ✅ Original email marked as read

### Dashboard:
- ✅ Recent activity shows email processing
- ✅ Task completion noted

### Logs:
- ✅ Email received logged
- ✅ Plan created logged
- ✅ Approval request created logged
- ✅ Approval decision logged
- ✅ Email sent logged

---

**Workflow Guide Version:** 2.0  
**Status:** ✅ Fully Implemented  
**Last Updated:** 2026-03-03  
**Tier:** Silver + Email MCP

---

*Generated by AI Employee - Silver Tier v2.0*  
*Complete Email Automation Workflow*
