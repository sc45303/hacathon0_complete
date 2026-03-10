# 🎯 AI Employee - Complete Working Guide

**Status:** ✅ **FULLY AUTOMATED**  
**Tier:** Silver Tier - Email Automation Complete

---

## 📋 Table of Contents

1. [What is AI Employee?](#what-is-ai-employee)
2. [Complete Architecture](#complete-architecture)
3. [How It Works - Step by Step](#how-it-works---step-by-step)
4. [Folder Structure](#folder-structure)
5. [All Components Explained](#all-components-explained)
6. [Automation Schedule](#automation-schedule)
7. [What's Automatic vs Manual](#whats-automatic-vs-manual)
8. [Testing & Verification](#testing--verification)

---

## What is AI Employee?

**AI Employee** is your **personal autonomous agent** that:
- ✅ Monitors your Gmail 24/7
- ✅ Reads and processes emails automatically
- ✅ Creates plans for complex tasks
- ✅ Drafts replies and waits for your approval
- ✅ Sends emails automatically after approval
- ✅ Maintains complete audit logs
- ✅ Updates dashboard in real-time

**Think of it as:** A virtual assistant that never sleeps, works in the background, and only asks you for approval before sending emails.

---

## Complete Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    AI EMPLOYEE SYSTEM                            │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────┐
│   Gmail Inbox    │
│  (Your Email)    │
└────────┬─────────┘
         │
         ▼ (Every 2 minutes)
┌──────────────────────────────────┐
│  1. GMAIL WATCHER                │
│  - Checks for UNREAD emails      │
│  - Creates EMAIL_*.md files      │
│  - Adds smart suggestions        │
└────────┬─────────────────────────┘
         │
         ▼ (Every 5 minutes)
┌──────────────────────────────────┐
│  2. AUTO EXECUTOR                │
│  - Reads EMAIL_*.md files        │
│  - Runs Qwen Code (AI)           │
│  - Creates plans if needed       │
│  - Creates approval requests     │
└────────┬─────────────────────────┘
         │
         ▼ (Automatic)
┌──────────────────────────────────┐
│  3. APPROVAL REQUEST             │
│  - Created in Pending_Approval/  │
│  - Contains draft reply          │
│  - Waits for YOUR approval       │
└────────┬─────────────────────────┘
         │
         ▼ (YOU do this manually)
┌──────────────────────────────────┐
│  4. HUMAN APPROVAL               │
│  - You review draft              │
│  - Move to Approved/ folder      │
└────────┬─────────────────────────┘
         │
         ▼ (Every 1 minute - AUTOMATIC!)
┌──────────────────────────────────┐
│  5. APPROVAL PROCESSOR           │
│  - Detects approved files        │
│  - Sends email via Gmail API     │
│  - Moves to Done/ folder         │
│  - Creates logs                  │
└────────┬─────────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│  6. COMPLETE                     │
│  - Email in Gmail Sent folder    │
│  - Dashboard updated             │
│  - Audit trail created           │
└──────────────────────────────────┘
```

---

## How It Works - Step by Step

### **Step 1: Email Arrives** (Automatic)

```
Someone sends email → sc3078745@gmail.com
Email sits in Gmail Inbox (UNREAD)
```

---

### **Step 2: Gmail Watcher Detects** (Every 2 min - Automatic)

```python
# What happens:
1. Gmail Watcher wakes up (every 2 minutes)
2. Connects to Gmail API
3. Searches for UNREAD emails
4. For each unread email:
   - Downloads email content
   - Creates EMAIL_<gmail_id>.md file
   - Adds smart suggestions
   - Adds Notes section for your instructions
   - Saves to Needs_Action/email/ folder
   - Marks email as "processed" in cache
```

**File Created:**
```markdown
---
type: email
from: sender@example.com
to: you@gmail.com
subject: Meeting Tomorrow
received: 2026-03-04T10:00:00
priority: normal
status: pending
gmail_id: abc123
---

## Email Content
Hi, are you available for the meeting tomorrow at 2 PM?

## Suggested Actions
- [ ] Answer the question(s) asked in this email
- [ ] Reply to sender
- [ ] Archive after processing

## Notes
**User Notes Section:**
[YOU ADD INSTRUCTIONS HERE]
```

---

### **Step 3: Auto Executor Processes** (Every 5 min - Automatic)

```python
# What happens:
1. Auto Executor wakes up (every 5 minutes)
2. Scans Needs_Action/email/ folder
3. For each EMAIL_*.md file:
   - Reads email content
   - Reads YOUR instructions from Notes section
   - Runs Qwen Code (AI) to process
   - Creates PLAN_*.md if complex task
   - Creates APPROVAL_*.md if reply needed
   - Moves EMAIL_*.md to Done/email/
   - Updates Dashboard
```

**If Email Needs Reply:**
```markdown
# PLAN_*.md Created
## Steps
1. Read email and understand request
2. Draft reply based on user instructions
3. Create approval request
4. Wait for human approval
5. Send email after approval
```

**Approval Request Created:**
```markdown
---
type: approval_request
action: email_send
to: sender@example.com
subject: Re: Meeting Tomorrow
---

## Reply Draft
Dear Sender,

Yes, I'm available for the meeting tomorrow at 2 PM.

Best regards,
You

## To Approve
Move this file to /Approved folder
```

---

### **Step 4: You Approve** (Manual - ONLY Step!)

```bash
# You see approval file in Pending_Approval/
# You review the draft reply
# You move it to Approved/ folder

move Pending_Approval\APPROVAL_*.md Approved\
```

**This is the ONLY manual step!** Everything else is 100% automatic.

---

### **Step 5: Approval Processor Sends** (Every 1 min - Automatic)

```python
# What happens:
1. Approval Processor wakes up (every 1 minute)
2. Scans Approved/ folder
3. For each APPROVAL_*.md file:
   - Reads approval data (to, subject, body)
   - Connects to Gmail API
   - Sends email with proper headers
   - Logs "email_sent" action
   - Moves file to Done/approvals/
   - Updates Dashboard
```

**Email Sent:**
```
From: sc3078745@gmail.com
To: sender@example.com
Subject: Re: Meeting Tomorrow
Body: Yes, I'm available for the meeting tomorrow at 2 PM.

✓ Email appears in Gmail Sent folder
✓ Complete audit trail created
```

---

## Folder Structure

```
AI_Employee_Vault/
│
├── 📁 Needs_Action/           # Items waiting to be processed
│   ├── 📁 email/             # Email files from Gmail
│   │   └── EMAIL_*.md        # Individual email files
│   ├── 📁 whatsapp/          # WhatsApp messages (future)
│   └── 📁 files/             # Other files
│
├── 📁 Plans/                 # Execution plans created by AI
│   └── PLAN_*.md            # Multi-step task plans
│
├── 📁 Pending_Approval/      # Waiting for YOUR approval
│   └── APPROVAL_*.md        # Approval requests with drafts
│
├── 📁 Approved/              # YOU moved files here
│   └── *.md                 # Ready to execute
│
├── 📁 Rejected/              # YOU rejected these
│   └── *.md                 # Won't be executed
│
├── 📁 Done/                  # Completed items
│   ├── 📁 email/            # Processed emails
│   ├── 📁 approvals/        # Executed approvals
│   └── 📁 files/            # Other completed items
│
├── 📁 Logs/                  # Audit logs
│   ├── 2026-03-04.json      # Daily log file
│   └── *.log                # Component logs
│
├── 📁 credentials/           # API credentials
│   ├── gmail_credentials.json
│   └── gmail_token.json
│
├── 📁 cache/                 # Processed item cache
│   └── processed_emails.json
│
├── 📁 scripts/               # All automation scripts
│   ├── automation_runner.py  # Main runner (runs everything)
│   ├── gmail_watcher.py      # Gmail monitoring
│   ├── auto_executor.py      # Qwen Code executor
│   ├── approval_processor.py # Sends approved emails
│   ├── approval_creator.py   # Creates approval requests
│   ├── orchestrator.py       # Task orchestrator
│   └── plan_generator.py     # Plan creator
│
├── 📁 mcp-servers/           # MCP servers
│   └── 📁 email-mcp/        # Email sending server
│       ├── index.js
│       └── package.json
│
├── 📄 Dashboard.md           # Real-time status
├── 📄 current_task.md        # Current task for AI
└── 📄 Company_Handbook.md    # Rules & procedures
```

---

## All Components Explained

### **1. Automation Runner** (Main Controller)

**File:** `scripts/automation_runner.py`

**What it does:**
- Runs ALL components automatically
- Starts 3 background threads:
  - Gmail Watcher (every 2 min)
  - Auto Executor (every 5 min)
  - Approval Processor (every 1 min)
- Keeps running until you press Ctrl+C

**How to start:**
```bash
python automation_runner.py
```

**Logs show:**
```
Running Gmail Watcher...
  [Gmail] Found 1 new emails
  [Gmail] Created action file: EMAIL_*.md
Running Auto Executor...
Running Approval Processor...
```

---

### **2. Gmail Watcher** (Email Detector)

**File:** `scripts/gmail_watcher.py`

**What it does:**
- Connects to Gmail API every 2 minutes
- Searches for UNREAD emails
- Downloads email content
- Creates EMAIL_*.md files
- Adds smart suggestions based on content
- Caches processed email IDs (no duplicates)

**Smart Suggestions:**
- Detects questions → "Answer the question"
- Detects meetings → "Add to calendar"
- Detects payments → "Process invoice"
- Detects job alerts → "Review opportunity"

---

### **3. Auto Executor** (AI Processor)

**File:** `scripts/auto_executor.py`

**What it does:**
- Runs every 5 minutes
- Scans Needs_Action/ folder
- Runs Qwen Code (AI) to process files
- Creates plans for complex tasks
- Creates approval requests for replies
- Moves files to Done/
- Updates Dashboard

**Qwen Code Instructions:**
- Reads email content
- Reads YOUR notes/instructions
- Drafts reply if needed
- Creates approval request
- Outputs: `<promise>TASK_COMPLETE</promise>`

---

### **4. Approval Creator** (Approval Request Generator)

**File:** `scripts/approval_creator.py`

**What it does:**
- Runs after Auto Executor
- Scans Plans/ folder
- Finds plans requiring approval
- Creates APPROVAL_*.md files
- Includes draft reply
- Includes original email context
- Saves to Pending_Approval/

---

### **5. Approval Processor** (Email Sender)

**File:** `scripts/approval_processor.py`

**What it does:**
- Runs every 1 minute
- Scans Approved/ folder
- For each approved file:
  - Extracts email details (to, subject, body)
  - Connects to Gmail API
  - Sends email with In-Reply-To headers
  - Logs action
  - Moves to Done/approvals/

**Email Sending:**
- Uses Gmail API directly
- Proper email threading
- Appears in Sent folder
- Complete audit trail

---

### **6. Orchestrator** (Task Coordinator)

**File:** `scripts/orchestrator.py`

**What it does:**
- Scans Needs_Action/ folder
- Prioritizes: EMAIL_* > WHATSAPP_* > FILE_*
- Creates current_task.md
- Gives Qwen Code instructions
- Updates Dashboard

**Priority System:**
1. Email files (highest priority)
2. WhatsApp files
3. Other files

---

### **7. Plan Generator** (Plan Creator)

**File:** `scripts/plan_generator.py`

**What it does:**
- Analyzes task complexity
- Creates PLAN_*.md for complex tasks
- Defines steps and timeline
- Marks if approval required

**Plan Template:**
```markdown
# Execution Plan: EMAIL_*.md

## Steps
1. Read email and understand request
2. Draft reply based on instructions
3. Create approval request
4. Wait for human approval
5. Send email after approval

## Estimated Time: 10 minutes
## Requires Approval: Yes
```

---

## Automation Schedule

| Component | Runs Every | What It Does |
|-----------|------------|--------------|
| **Gmail Watcher** | 2 minutes | Checks Gmail for new emails |
| **Auto Executor** | 5 minutes | Processes emails with AI |
| **Approval Processor** | 1 minute | Sends approved emails |
| **Approval Creator** | After Auto Executor | Creates approval requests |

**All run automatically in background!**

---

## What's Automatic vs Manual

### ✅ **100% AUTOMATIC:**

1. **Email Detection** - Gmail Watcher checks every 2 minutes
2. **File Creation** - EMAIL_*.md created automatically
3. **AI Processing** - Qwen Code runs every 5 minutes
4. **Plan Creation** - Plans created for complex tasks
5. **Approval Creation** - Approval requests created automatically
6. **Email Sending** - Approved emails sent automatically
7. **Logging** - All actions logged automatically
8. **Dashboard Updates** - Updated after each action

### ⚠️ **MANUAL (Only 1 Step):**

**Approve Emails:**
```bash
# When you see approval file in Pending_Approval/
# Review the draft reply
# Move to Approved/ folder

move Pending_Approval\APPROVAL_*.md Approved\
```

**That's it!** Only 1 manual step in the entire flow.

---

## Testing & Verification

### **Test Complete Flow:**

```bash
# 1. Send email to yourself
# To: sc3078745@gmail.com
# Subject: Test Automation
# Body: Please reply to verify automation

# 2. Wait 2-7 minutes (automation is running)

# 3. Check email file created
dir Needs_Action\email\

# 4. Check approval created (wait 5-7 min)
dir Pending_Approval\

# 5. Approve email
move Pending_Approval\APPROVAL_*.md Approved\

# 6. Wait 1 minute (Approval Processor runs automatically)

# 7. Verify email sent
# Open Gmail → Sent folder
# Find: Re: Test Automation
```

---

### **Verify Each Component:**

**Gmail Watcher:**
```bash
python gmail_watcher.py --diagnostic
# Should show: "Found X new emails"
```

**Auto Executor:**
```bash
python auto_executor.py --once
# Should process emails and create approvals
```

**Approval Processor:**
```bash
python approval_processor.py --once
# Should send approved emails
```

**Check Logs:**
```bash
type scripts\logs\automation_runner.log
type scripts\logs\gmail_watcher.log
type scripts\logs\auto_executor.log
type scripts\logs\approval_processor.log
```

---

## 🎯 Summary

### **How AI Employee Works:**

1. **Email arrives** → Gmail Watcher detects (2 min)
2. **File created** → EMAIL_*.md in Needs_Action/email/
3. **AI processes** → Qwen Code reads & drafts reply (5 min)
4. **Approval created** → APPROVAL_*.md in Pending_Approval/
5. **You approve** → Move file to Approved/ (MANUAL)
6. **Email sent** → Approval Processor sends (1 min)
7. **Complete** → Email in Sent, logs created, dashboard updated

### **Key Features:**

✅ **Fully Automated** - Runs 24/7 in background  
✅ **Smart Suggestions** - AI suggests actions based on content  
✅ **Human-in-the-Loop** - You approve before sending  
✅ **Complete Audit** - Every action logged  
✅ **Gmail Integration** - Official Gmail API  
✅ **Real-time Updates** - Dashboard always current  

### **What You Do:**

1. **Start automation** (once): `python automation_runner.py`
2. **Send/receive emails** (normal usage)
3. **Approve replies** (when approval files appear)
4. **Everything else** → AUTOMATIC!

---

**Last Updated:** 2026-03-04  
**Status:** ✅ Fully Automated & Working  
**Next:** Keep automation running, approve emails when needed!
