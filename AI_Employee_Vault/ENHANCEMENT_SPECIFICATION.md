# 🎯 AI EMPLOYEE ENHANCEMENT SPECIFICATION

**Complete Workflow for Email & LinkedIn Automation**

---

## 📧 ENHANCED EMAIL WATCHER

### **Workflow:**

```
1. New email arrives at sc3078745@gmail.com
   ↓ (Gmail Watcher - every 2 min)
2. Create file in Needs_Action/email/
   Content:
   - Email details (from, to, subject, body)
   - AI suggestions for action
   - User options (reply manually, AI auto-reply, custom reply)
   ↓ (Qwen Reasoning - every 30 sec)
3. Read email file + user decisions
   ↓
4. Create Plan.md based on decision:
   - If user will reply → Plan for user reply
   - If AI auto-reply → Plan for AI-generated reply
   - If custom reply → Plan to send user's exact reply
   ↓
5. Execute plan automatically:
   - If approval needed → Move to Pending_Approval/
   - After approval → Send email
   - If no approval → Send immediately
   ↓
6. Move to Done/email/
7. Create logs
8. Update Dashboard
```

---

### **Email File Structure:**

```markdown
---
type: email
from: sender@example.com
to: sc3078745@gmail.com
subject: Email Subject
received: 2026-03-09T21:30:00
priority: normal
status: needs_action
gmail_id: 19cd3552e06555c7
---

## Email Content

[Full email body here]

---

## AI Suggestions

### Recommended Actions:
1. **Reply Required** - This email needs a response
2. **Priority**: Normal
3. **Category**: Business Inquiry

### Suggested Reply Options:

**Option 1: AI Auto-Reply**
The AI can automatically send a professional reply.

**Option 2: Manual Reply**
You can write and send the reply yourself.

**Option 3: Custom Reply**
Add your custom reply below, and AI will send it.

---

## User Actions

### Selected Option: [AUTO_REPLY | MANUAL_REPLY | CUSTOM_REPLY]

### Custom Reply (if Option 3):
[User writes their exact reply here]

---

## Instructions for Qwen

Based on the selected option above:
- If AUTO_REPLY: Generate and send professional reply
- If MANUAL_REPLY: Wait for user to send manually
- If CUSTOM_REPLY: Send the exact reply written above

---

## Approval Required: [YES | NO]

If YES: Move to Pending_Approval/ before sending
If NO: Send immediately
```

---

## 💼 ENHANCED LINKEDIN AUTOMATION

### **Workflow:**

```
Daily Automated Posts:
┌─────────────────────────────────────────┐
│ 1. LinkedIn Scheduler (Daily at 9 AM)   │
│    ↓                                     │
│ 2. Generate post content                │
│    ↓                                     │
│ 3. Create file in Scheduled/            │
│    (with future timestamp)              │
│    ↓                                     │
│ 4. Wait until scheduled time            │
│    ↓                                     │
│ 5. Auto-publish at scheduled time       │
│    ↓                                     │
│ 6. Move to Posted/                      │
│    ↓                                     │
│ 7. Log and update Dashboard             │
└─────────────────────────────────────────┘

Manual Immediate Posts:
┌─────────────────────────────────────────┐
│ 1. User creates file in Manual/         │
│    ↓                                     │
│ 2. Qwen processes immediately           │
│    ↓                                     │
│ 3. Creates post draft                   │
│    ↓                                     │
│ 4. User approves (if required)          │
│    ↓                                     │
│ 5. Publish immediately                  │
│    ↓                                     │
│ 6. Move to Posted/                      │
│    ↓                                     │
│ 7. Log and update Dashboard             │
└─────────────────────────────────────────┘
```

---

### **Folder Structure:**

```
AI_Employee_Vault/
├── LinkedIn/
│   ├── Scheduled/           # Future scheduled posts
│   │   ├── 2026-03-10_post.md
│   │   ├── 2026-03-11_post.md
│   │   └── ...
│   ├── Manual/              # Immediate manual posts
│   │   └── user_created_post.md
│   ├── Posted/              # Already published
│   │   └── posted_posts.md
│   ├── Templates/           # Post templates
│   │   ├── daily_insight.md
│   │   ├── business_update.md
│   │   └── tip_post.md
│   └── config.json          # Scheduler config
│
├── Needs_Action/
│   └── email/
│       └── EMAIL_*.md
│
├── Plans/
│   └── PLAN_*.md
│
├── Pending_Approval/
│   ├── EMAIL_DRAFT_*.md
│   └── LINKEDIN_POST_*.md
│
├── Approved/
│
├── Done/
│   ├── email/
│   └── social/linkedin/
│
└── Logs/
```

---

## 🔧 FILES TO CREATE/UPDATE

### **1. Enhanced Gmail Watcher**
- `scripts/gmail_watcher_enhanced.py`
- Creates detailed email files with suggestions
- Includes user action options

### **2. Email Reply Generator**
- `scripts/email_reply_generator.py`
- Generates AI replies based on email content
- Supports custom user replies

### **3. LinkedIn Scheduler**
- `scripts/linkedin_scheduler.py`
- Creates daily scheduled posts
- Manages posting queue

### **4. LinkedIn Manual Poster**
- `scripts/linkedin_manual_poster.py`
- Handles immediate manual posts
- Integrates with Qwen CLI

### **5. Plan Executor**
- `scripts/plan_executor.py`
- Automatically executes plans in Plans/ folder
- Handles approval workflow

### **6. Dashboard Updater**
- `scripts/dashboard_updater.py`
- Auto-updates Dashboard.md
- Real-time status

---

## 🚀 QWEN CLI INTEGRATION

### **Maintained Commands:**

```bash
# Email commands
qwen "Send email to test@example.com about Meeting"
qwen "Reply to last email from John"
qwen "What emails need action?"

# LinkedIn commands
qwen "Post on LinkedIn about AI trends"
qwen "Schedule LinkedIn post for tomorrow 9 AM"
qwen "What's scheduled on LinkedIn?"

# Status commands
qwen "What's the current status?"
qwen "Show me pending approvals"
qwen "What tasks are in progress?"
```

### **Enhanced Commands:**

```bash
# Email with options
qwen "Process emails in Needs_Action with auto-reply"
qwen "Show me email suggestions for EMAIL_*.md"

# LinkedIn scheduling
qwen "Schedule daily LinkedIn posts at 9 AM"
qwen "Create LinkedIn post for manual approval"
```

---

## 📊 COMPLETE WORKFLOW EXAMPLE

### **Email Example:**

**Step 1: Email Arrives**
```
From: client@example.com
Subject: Project Update Request
```

**Step 2: File Created in Needs_Action/**
```markdown
---
type: email
from: client@example.com
to: sc3078745@gmail.com
subject: Project Update Request
received: 2026-03-09T21:30:00
---

## Email Content

Hi, can you please send me the latest project update?

---

## AI Suggestions

**Recommended Action:** Reply Required
**Priority:** High
**Category:** Client Request

**Suggested Options:**
1. AI Auto-Reply: Send project status update
2. Manual Reply: You write and send
3. Custom Reply: Add your exact reply

---

## User Actions

**Selected Option:** CUSTOM_REPLY

**Custom Reply:**
Hi, yes I'll send the update by EOD today. Thanks!

**Approval Required:** NO

---

## Instructions for Qwen

Send the custom reply immediately (no approval needed)
```

**Step 3: Qwen Creates Plan**
```markdown
---
id: PLAN_EMAIL_20260309_213000
type: email_reply
priority: high
---

# Plan: Reply to Client Email

## Steps:
1. Send custom reply via Gmail API
2. No approval needed
3. Log action
4. Move to Done/
```

**Step 4: Plan Executor Runs**
```bash
# Automatically executes
[GMAIL] Email sent to client@example.com
[LOG] Action logged
[MOVE] Moved to Done/email/
```

---

### **LinkedIn Example:**

**Daily Automated Post:**

**Step 1: Scheduler Creates Post (Day Before)**
```markdown
---
type: linkedin_scheduled
scheduled_for: 2026-03-10T09:00:00
status: scheduled
---

# Daily AI Insight - March 10

Today's insight: AI automation is transforming business workflows...

#AI #Automation
```

**Step 2: Wait Until Scheduled Time**

**Step 3: Auto-Publish at 9 AM**
```bash
[LINKEDIN] Post published at scheduled time
[MOVE] Moved to Posted/
[LOG] Action logged
```

**Manual Immediate Post:**

**Step 1: User Creates File**
```bash
notepad LinkedIn/Manual/immediate_post.md
```

**Content:**
```markdown
---
type: linkedin_manual
priority: high
---

# Immediate Post

🚀 Just launched our new AI Employee system!

#AI #Automation #Launch
```

**Step 2: Qwen Processes**
```bash
qwen "Post this on LinkedIn immediately"
```

**Step 3: Publish**
```bash
[LINKEDIN] Post published immediately
[MOVE] Moved to Posted/
```

---

## ✅ IMPLEMENTATION CHECKLIST

### **Email Watcher:**
- [ ] Enhanced Gmail watcher with suggestions
- [ ] Email reply generator
- [ ] User action options (AUTO/MANUAL/CUSTOM)
- [ ] Plan creation based on user decision
- [ ] Automatic plan execution
- [ ] Approval workflow integration
- [ ] Dashboard auto-update

### **LinkedIn Automation:**
- [ ] Daily scheduler (creates posts in advance)
- [ ] Scheduled posts folder structure
- [ ] Manual posts folder
- [ ] Auto-publish at scheduled time
- [ ] Immediate manual posting
- [ ] Posted archive
- [ ] Qwen CLI integration

### **Plan Executor:**
- [ ] Monitors Plans/ folder
- [ ] Executes plans automatically
- [ ] Handles approval workflow
- [ ] Logs all actions
- [ ] Moves to Done/

### **Dashboard:**
- [ ] Auto-update on task completion
- [ ] Real-time status
- [ ] Pending approvals count
- [ ] Recent activity log

---

**This specification maintains Qwen CLI while adding all requested enhancements!**

---

*Generated: 2026-03-09 21:30 PM*  
*AI Employee Enhancement Spec*
