# AI EMPLOYEE WORKFLOW - CORRECT USAGE

**IMPORTANT: Your AI Employee follows a structured workflow. All actions MUST go through this flow.**

---

## ✅ CORRECT WORKFLOW

```
┌─────────────────────────────────────────────────────────────────┐
│                    COMPLETE AI EMPLOYEE FLOW                     │
└─────────────────────────────────────────────────────────────────┘

1. USER COMMAND (CLI)
   ↓
   qwen "Send email to..."
   ↓
2. INBOX (Task Created)
   ↓
   File: Inbox/EMAIL_REQ_*.md
   ↓
3. QWEN REASONING LOOP (Processes every 30 sec)
   ↓
   Reads task → Analyzes → Creates Plan
   ↓
4. PLANS (Action Plan Created)
   ↓
   File: Plans/PLAN_*.md
   ↓
5. PENDING_APPROVAL (Draft Created)
   ↓
   File: Pending_Approval/EMAIL_DRAFT_*.md
   ↓
6. HUMAN APPROVAL (YOU do this)
   ↓
   Command: move Pending_Approval\*.md Approved/
   ↓
7. APPROVED (Ready for Execution)
   ↓
   File moved to: Approved/
   ↓
8. MCP EXECUTION (Automatic)
   ↓
   send_email_via_mcp skill
   ↓
9. LOGS (Audit Trail)
   ↓
   File: Logs/YYYY-MM-DD.jsonl
   ↓
10. DONE (Completed)
    ↓
    File: Done/email/*.md
    ↓
11. DASHBOARD (Updated)
    ↓
    Dashboard.md shows activity
```

---

## ❌ WRONG WAY (What Qwen Should NOT Do)

```
User Command → Direct Execution (Browser/API) → Done

This bypasses:
✗ No Inbox task
✗ No Plan.md
✗ No Approval workflow
✗ No Logging
✗ No Dashboard update
✗ NO AI EMPLOYEE STRUCTURE!
```

---

## 🚀 HOW TO USE (Step by Step)

### Example 1: Send Email

**Step 1: Give Command**
```bash
cd AI_Employee_Vault/scripts
qwen "Send email to client@example.com about meeting tomorrow at 2pm"
```

**Response:**
```
[OK] Email request created in Inbox!
To: client@example.com
Subject: meeting tomorrow at 2pm

WORKFLOW STATUS:
1. Task saved to: Inbox/EMAIL_REQ_20260307_*.md
2. Qwen Reasoning Loop will process it (within 30 seconds)
3. Email draft will be created in: Pending_Approval/
4. YOU must approve: move Pending_Approval\EMAIL_*.md Approved/
5. Email will be sent automatically via MCP
6. Result logged in: Done/email/
```

**Step 2: Watch Qwen Work**
```bash
# Check Inbox (task is there)
ls Inbox/EMAIL_REQ_*.md

# Wait 30 seconds for Qwen Reasoning Loop

# Check Plans (plan created)
ls Plans/PLAN_*.md

# Check Pending_Approval (draft created)
ls Pending_Approval/
```

**Step 3: Approve**
```bash
# Review the draft
type Pending_Approval\EMAIL_DRAFT_*.md

# Approve (move to Approved)
move Pending_Approval\EMAIL_DRAFT_*.md Approved/
```

**Step 4: Automatic Execution**
```
Approval Processor detects file in Approved/
  ↓
Executes send_email_via_mcp skill
  ↓
Email sent via Gmail API
  ↓
Logged in Logs/
  ↓
Moved to Done/email/
  ↓
Dashboard updated
```

**Step 5: Verify**
```bash
# Check if sent
ls Done/email/

# Check logs
type Logs\*.jsonl

# Check Dashboard
type Dashboard.md
```

---

### Example 2: LinkedIn Post

**Step 1: Give Command**
```bash
qwen "Post on LinkedIn about AI automation trends in 2026"
```

**Response:**
```
[OK] LinkedIn post request created in Inbox!
Content: AI automation trends in 2026...
Hashtags: #AI #Automation

WORKFLOW STATUS:
1. Task saved to: Inbox/LINKEDIN_REQ_*.md
2. Qwen Reasoning Loop will process it
3. Post draft in: Pending_Approval/
4. YOU approve: move Pending_Approval\LINKEDIN_*.md Approved/
5. Post via MCP integration
6. Logged in: Done/social/linkedin/
```

**Step 2: Qwen Processes**
```bash
# Wait 30 seconds

# Check Plans
ls Plans/PLAN_*.md

# Check Pending_Approval
ls Pending_Approval/LINKEDIN_POST_*.md
```

**Step 3: Approve**
```bash
# Review
type Pending_Approval\LINKEDIN_POST_*.md

# Approve
move Pending_Approval\LINKEDIN_POST_*.md Approved/
```

**Step 4: Automatic Posting**
```
Approval Processor detects file
  ↓
Executes post_to_linkedin_via_mcp skill
  ↓
Posted via MCP (NOT browser automation!)
  ↓
Logged in Logs/
  ↓
Moved to Done/social/linkedin/
  ↓
Dashboard updated
```

**Step 5: Verify**
```bash
# Check if posted
ls Done/social/linkedin/

# Check logs
type Logs\linkedin\*.log
```

---

## 📋 MONITORING THE WORKFLOW

### Check Each Stage

```bash
# 1. Inbox (new tasks)
ls Inbox/

# 2. Plans (active processing)
ls Plans/

# 3. Pending Approval (needs your approval)
ls Pending_Approval/

# 4. Approved (ready to execute)
ls Approved/

# 5. Done (completed)
ls Done/

# 6. Logs (audit trail)
ls Logs/
```

### Watch Qwen Reasoning Loop

```bash
# In one terminal, run Qwen loop
python qwen_reasoning_loop.py --continuous

# In another terminal, create task
qwen "Send email to test@example.com about test"

# Watch it process in real-time!
```

---

## ⚠️ IMPORTANT RULES

### 1. NO DIRECT EXECUTION
Qwen CLI must NOT:
- ❌ Call Gmail API directly
- ❌ Open browser for LinkedIn
- ❌ Execute actions without approval
- ❌ Bypass the workflow

### 2. ALWAYS FOLLOW STRUCTURE
Every action MUST:
- ✅ Create task in Inbox/
- ✅ Generate Plan.md in Plans/
- ✅ Create draft in Pending_Approval/
- ✅ Wait for human approval
- ✅ Execute via MCP
- ✅ Log in Logs/
- ✅ Move to Done/
- ✅ Update Dashboard

### 3. HUMAN-IN-THE-LOOP
Sensitive actions REQUIRE approval:
- ✅ Email sending → Approval required
- ✅ LinkedIn posting → Approval required
- ✅ Payments → Approval required
- ✅ File deletions → Approval required

---

## 🔧 TROUBLESHOOTING

### Task Not Processing?

```bash
# Check if Qwen Reasoning Loop is running
python qwen_reasoning_loop.py --continuous

# Check Inbox for tasks
ls Inbox/

# Check for errors in logs
type Logs\*.jsonl
```

### Draft Not Created?

```bash
# Check Plans folder
ls Plans/

# Run Qwen loop manually
python qwen_reasoning_loop.py --run-once

# Check logs
type Logs\*.jsonl
```

### Approval Not Executing?

```bash
# Check Approved folder
ls Approved/

# Run approval processor
python approval_workflow.py --run-once

# Check logs
type Logs\*.jsonl
```

---

## 📊 WORKFLOW STATUS COMMANDS

```bash
# Overall status
qwen "What's the status?"

# Pending approvals
qwen "Show pending approvals"

# Active plans
ls Plans/

# Recent activity
type Logs\*.jsonl | Select-Object -Last 10

# Dashboard
type Dashboard.md
```

---

## 🎯 SUMMARY

**When you give a command to Qwen CLI:**

1. ✅ Task created in **Inbox/**
2. ⏳ Qwen Reasoning Loop processes (30 sec)
3. 📋 Plan.md created in **Plans/**
4. 📝 Draft created in **Pending_Approval/**
5. 👉 **YOU approve** (move to Approved/)
6. ⚡ MCP executes automatically
7. 📝 Logged in **Logs/**
8. ✅ Moved to **Done/**
9. 📊 **Dashboard.md** updated

**This is the AI EMPLOYEE STRUCTURE for the hackathon!**

**NO DIRECT EXECUTION - ALWAYS FOLLOW THE WORKFLOW!**

---

*Generated: 2026-03-07*  
*AI Employee Silver Tier*  
*Hackathon 0 - Proper Workflow Enforcement*
