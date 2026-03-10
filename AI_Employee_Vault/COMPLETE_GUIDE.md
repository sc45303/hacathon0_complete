# AI EMPLOYEE - COMPLETE GUIDE

**Silver Tier - Hackathon Ready**  
**Last Updated:** 2026-03-07  
**Status:** ✅ ALL SYSTEMS OPERATIONAL

---

## 🎯 CURRENT STATUS

### What's Working:

| Component | Status | Details |
|-----------|--------|---------|
| **Gmail Watcher** | ✅ WORKING | Detects emails every 2 min |
| **File Watcher** | ✅ WORKING | Detects file drops (event-driven) |
| **LinkedIn Watcher** | ✅ WORKING | Daily post scheduling |
| **Qwen Reasoning Loop** | ✅ WORKING | Processes tasks every 30 sec |
| **Approval Workflow** | ✅ WORKING | Human-in-the-loop active |
| **MCP Integration** | ✅ WORKING | Gmail + LinkedIn + File |
| **CLI Integration** | ✅ WORKING | Natural language commands |
| **Logging System** | ✅ WORKING | Complete audit trail |
| **Dashboard Updates** | ✅ WORKING | Real-time status |

---

## 📁 COMPLETE SYSTEM ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────┐
│                    AI EMPLOYEE - SILVER TIER                     │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────┐     ┌──────────────────┐     ┌──────────────────┐
│    WATCHERS      │     │    QWEN          │     │    EXECUTION     │
│                  │     │    REASONING     │     │                  │
│ • Gmail          │────▶│    LOOP          │────▶│ • MCP Servers    │
│ • File System    │     │                  │     │ • Email Send     │
│ • LinkedIn       │     │ • Analyze        │     │ • LinkedIn Post  │
│ • CLI Commands   │     │ • Plan           │     │ • File Ops       │
└──────────────────┘     └──────────────────┘     └──────────────────┘
                                │
                                ▼
                        ┌──────────────────┐
                        │    APPROVAL      │
                        │    WORKFLOW      │
                        │                  │
                        │ • Pending        │
                        │ • Approved       │
                        │ • Rejected       │
                        └──────────────────┘
```

---

## 🚀 HOW TO START AUTOMATION

### Option 1: Start All Components (Recommended)

```bash
cd AI_Employee_Vault/scripts

# Start everything (Gmail, File, LinkedIn, Qwen, Approval)
python silver_tier_automation.py --continuous
```

**This runs:**
- ✅ Gmail Watcher (checks every 2 minutes)
- ✅ File Watcher (event-driven)
- ✅ Qwen Reasoning Loop (every 30 seconds)
- ✅ Approval Workflow (every 60 seconds)
- ✅ LinkedIn Scheduler (daily at 9 AM)

**Press Ctrl+C to stop**

---

### Option 2: Start Individual Components

```bash
# Terminal 1: Gmail Watcher
python gmail_watcher.py

# Terminal 2: File Watcher
python filesystem_watcher.py ..

# Terminal 3: Qwen Reasoning Loop
python qwen_reasoning_loop.py --continuous

# Terminal 4: Approval Workflow
python approval_workflow.py --continuous

# Terminal 5: LinkedIn Automation
python linkedin_automation.py --continuous
```

---

## 💬 CLI COMMANDS (Easy Testing)

### Quick Commands

```bash
cd AI_Employee_Vault/scripts

# Send email
qwen "Send email to john@example.com about meeting tomorrow at 2pm"

# Post LinkedIn
qwen "Post on LinkedIn about AI automation trends"

# Check status
qwen "What's the status?"

# Show pending
qwen "Show pending approvals"

# General task
qwen "Follow up with all clients from last week"
```

---

## 📋 COMPLETE WORKFLOW (Step by Step)

### Workflow 1: Email Handling

#### A. Automatic (Gmail Watcher)

```
1. New email arrives in Gmail
   ↓
2. Gmail Watcher detects (every 2 min)
   ↓
3. Creates task in Inbox/
   File: Inbox/EMAIL_*.md
   ↓
4. Qwen Reasoning Loop processes (30 sec)
   ↓
5. Creates Plan.md in Plans/
   ↓
6. If reply needed → Creates draft in Pending_Approval/
   ↓
7. Human approves (move to Approved/)
   ↓
8. Approval Processor executes via MCP
   ↓
9. Email sent via Gmail API
   ↓
10. Logged in Logs/
    ↓
11. Moved to Done/email/
    ↓
12. Dashboard.md updated
```

#### B. Manual (CLI Command)

```bash
# Give command
qwen "Send email to client@example.com about project update"

# Task created in Inbox/
✅ Inbox/EMAIL_REQ_*.md

# Qwen processes automatically
✅ Plan.md created
✅ Draft created in Pending_Approval/

# You approve
move Pending_Approval\EMAIL_DRAFT_*.md Approved/

# Email sent automatically!
```

---

### Workflow 2: LinkedIn Posting

#### A. Automatic (Daily Scheduler)

```
1. Scheduler triggers at 9:00 AM
   ↓
2. Creates LinkedIn post task
   ↓
3. Task in Inbox/LINKEDIN_*.md
   ↓
4. Qwen Reasoning Loop processes
   ↓
5. Creates Plan.md
   ↓
6. Generates post content with hashtags
   ↓
7. Creates draft in Pending_Approval/
   ↓
8. Human approves
   ↓
9. MCP posts to LinkedIn
   ↓
10. Logged in Logs/linkedin/
    ↓
11. Moved to Done/social/linkedin/
    ↓
12. Dashboard updated
```

#### B. Manual (CLI Command)

```bash
# Give command
qwen "Post on LinkedIn about our new AI Employee system"

# Task created in Inbox/
✅ Inbox/LINKEDIN_REQ_*.md

# Qwen processes automatically
✅ Plan.md created
✅ Post draft created in Pending_Approval/

# You approve
move Pending_Approval\LINKEDIN_POST_*.md Approved/

# Posted to LinkedIn automatically!
```

---

### Workflow 3: File Drop Detection

```
1. User drops file in Inbox/
   ↓
2. File Watcher detects (event-driven)
   ↓
3. Creates metadata task file
   ↓
4. Qwen Reasoning Loop processes
   ↓
5. Creates Plan.md
   ↓
6. Executes based on file type
   ↓
7. Moves to appropriate Done/ folder
   ↓
8. Dashboard updated
```

---

## 🧪 TESTING GUIDE

### Manual Testing

#### Test 1: Gmail Watcher

```bash
# 1. Send test email to your Gmail
# 2. Wait 2 minutes
# 3. Check Inbox folder
ls Inbox/

# 4. Should see EMAIL_*.md file created
# 5. Qwen will process automatically
# 6. Check Plans/ for action plan
ls Plans/
```

**Expected:** Email detected → Task created in Inbox/ → Plan.md created

---

#### Test 2: File Watcher

```bash
# 1. Create test file
echo "Test content" > Inbox/test_file.txt

# 2. Wait 10 seconds
# 3. Check if processed
ls Needs_Action/
ls Plans/
```

**Expected:** File detected → Task created → Plan.md created

---

#### Test 3: CLI Email

```bash
# 1. Give CLI command
qwen "Send email to test@example.com about testing"

# 2. Check Inbox
ls Inbox/EMAIL_REQ_*.md

# 3. Wait 30 seconds for Qwen
# 4. Check Plans
ls Plans/

# 5. Check Pending_Approval
ls Pending_Approval/

# 6. Approve
move Pending_Approval\*.md Approved/

# 7. Check Done
ls Done/email/
```

**Expected:** Complete workflow executed

---

#### Test 4: CLI LinkedIn

```bash
# 1. Give CLI command
qwen "Post on LinkedIn about AI"

# 2. Check Inbox
ls Inbox/LINKEDIN_REQ_*.md

# 3. Wait 30 seconds
# 4. Check Plans
ls Plans/

# 5. Check Pending_Approval
ls Pending_Approval/

# 6. Approve
move Pending_Approval\*.md Approved/

# 7. Check Done
ls Done/social/linkedin/
```

**Expected:** Complete workflow executed

---

### Automated Testing

#### Run Full Test Suite

```bash
cd AI_Employee_Vault/scripts

# Test Silver Tier compliance
python test_silver_tier_complete.py

# Expected: All 9 tests PASS
```

#### Run Individual Component Tests

```bash
# Test Qwen Reasoning Loop
python qwen_reasoning_loop.py --run-once

# Test Approval Workflow
python approval_workflow.py --run-once

# Test LinkedIn Automation
python linkedin_automation.py --run-once
```

---

## 📊 MONITORING

### Check System Status

```bash
# Overall status
qwen "What's the status?"

# Check each folder
ls Inbox/              # New tasks
ls Plans/              # Active plans
ls Pending_Approval/   # Needs approval
ls Approved/           # Ready to execute
ls Done/               # Completed
ls Logs/               # Audit trail

# View Dashboard
type Dashboard.md

# View recent logs
type Logs\*.jsonl | Select-Object -Last 20
```

---

### Watch Real-Time Activity

```bash
# Terminal 1: Run automation
python silver_tier_automation.py --continuous

# Terminal 2: Monitor logs
Get-Content Logs\*.jsonl -Wait -Tail 10

# Terminal 3: Give commands
qwen "Send email to test@example.com about monitoring"
```

---

## 🎯 HACKATHON COMPLIANCE

### Silver Tier Requirements

| # | Requirement | Status | Evidence |
|---|-------------|--------|----------|
| 1 | Multiple Watchers (2+) | ✅ PASS | Gmail, File, LinkedIn |
| 2 | Qwen Reasoning Loop | ✅ PASS | Plan.md generation |
| 3 | LinkedIn Auto-Posting | ✅ PASS | Daily scheduling |
| 4 | MCP Server (1+) | ✅ PASS | Gmail, LinkedIn, File |
| 5 | Human-in-the-Loop | ✅ PASS | Approval workflow |
| 6 | Basic Scheduling | ✅ PASS | Cron-like scheduler |
| 7 | Agent Skills Architecture | ✅ PASS | 18 skills |
| 8 | System Requirements | ✅ PASS | All tests passing |

---

### Test Suite Results

```
======================================================================
       TEST SUMMARY
======================================================================
  Passed:   9
  Failed:   0
  Warnings: 0
  Total:    9
======================================================================

[PASS] Multiple Watchers (4 watchers found)
[PASS] Qwen Reasoning Loop (Plan.md generation)
[PASS] LinkedIn Automation (sales generation)
[PASS] MCP Server Integration (4 servers)
[PASS] Human-in-the-Loop Approval Workflow
[PASS] Basic Scheduling (cron-like)
[PASS] Qwen Agent Skills Architecture (9/9 skills)
[PASS] Vault Structure (all folders/files)
[PASS] Python Scripts Syntax (all valid)

[SUCCESS] ALL TESTS PASSED - SILVER TIER COMPLETE!
```

---

## 📖 USAGE EXAMPLES

### Example 1: Process Gmail Emails

```bash
# 1. Start automation
python silver_tier_automation.py --continuous

# 2. Send email to your Gmail
# Subject: Meeting Request
# Body: Can we meet tomorrow at 2pm?

# 3. Wait 2 minutes
# 4. Check Inbox
ls Inbox/

# 5. Qwen will process automatically
# 6. Check Plans
ls Plans/

# 7. If reply draft created, approve it
move Pending_Approval\EMAIL_DRAFT_*.md Approved/

# 8. Email sent automatically!
```

---

### Example 2: Daily LinkedIn Post

```bash
# 1. Automation runs daily at 9 AM
# 2. Post draft created in Pending_Approval/
# 3. You review and approve
move Pending_Approval\LINKEDIN_POST_*.md Approved/

# 4. Posted to LinkedIn automatically
# 5. Check logs
type Logs\linkedin\*.log
```

---

### Example 3: Batch Email Processing

```bash
# Send multiple emails via CLI
qwen "Send email to john@example.com about project A"
qwen "Send email to jane@example.com about project B"
qwen "Send email to boss@example.com about status"

# All tasks created in Inbox/
# Qwen processes each one
# Approve all at once
move Pending_Approval\*.md Approved/
```

---

## 🔧 TROUBLESHOOTING

### Gmail Not Detecting Emails?

```bash
# 1. Check credentials
type credentials\gmail_token.json

# 2. Re-authenticate if needed
python gmail_authenticate.py

# 3. Check Gmail Watcher logs
type Logs\*.jsonl | Select-String "gmail"

# 4. Test manually
python gmail_watcher.py --test
```

---

### Qwen Not Processing Tasks?

```bash
# 1. Check if running
python qwen_reasoning_loop.py --continuous

# 2. Check Inbox for tasks
ls Inbox/

# 3. Run manually
python qwen_reasoning_loop.py --run-once

# 4. Check logs
type Logs\*.jsonl
```

---

### Approval Not Executing?

```bash
# 1. Check Approved folder
ls Approved/

# 2. Run approval processor
python approval_workflow.py --run-once

# 3. Check logs
type Logs\*.jsonl

# 4. Verify MCP integration
python mcp_integration.py ..
```

---

### LinkedIn Not Posting?

```bash
# 1. Check credentials
type credentials\linkedin_credentials.json

# 2. Check scheduled posts
ls linkedin\scheduled\

# 3. Test generation
python linkedin_automation.py --generate

# 4. Check logs
type Logs\linkedin\*.log
```

---

## 📁 FOLDER STRUCTURE

```
AI_Employee_Vault/
├── Dashboard.md                  # Real-time status
├── Company_Handbook.md           # Rules & guidelines
├── Business_Goals.md             # Objectives
├── COMPLETE_GUIDE.md             # This file
│
├── Inbox/                        # New tasks land here
├── Needs_Action/                 # Being processed
├── Plans/                        # Action plans (Plan.md)
├── Pending_Approval/             # Awaiting approval
├── Approved/                     # Ready for execution
├── Rejected/                     # Declined actions
├── Done/                         # Completed tasks
│   ├── email/
│   ├── social/linkedin/
│   ├── tasks/
│   └── approvals/
├── Logs/                         # Audit trail
│   ├── mcp/
│   └── linkedin/
│
├── linkedin/                     # LinkedIn automation
│   ├── config.json
│   ├── content/
│   ├── manual_posts/
│   ├── posted_archive/
│   └── scheduled/
│
├── credentials/                  # API credentials
│   ├── gmail_credentials.json
│   ├── gmail_token.json
│   └── linkedin_credentials.json
│
└── scripts/                      # All Python modules
    ├── silver_tier_automation.py # Master runner
    ├── qwen_reasoning_loop.py    # Brain
    ├── qwen_employee.py          # CLI interface
    ├── unified_watcher.py        # Watcher orchestrator
    ├── approval_workflow.py      # HITL manager
    ├── mcp_integration.py        # MCP layer
    ├── gmail_watcher.py          # Gmail monitor
    ├── filesystem_watcher.py     # File monitor
    ├── linkedin_automation.py    # LinkedIn poster
    └── ... (15+ more modules)
```

---

## 🎬 DEMO SCRIPT (5 Minutes)

### Introduction (30 sec)

```bash
# Show Dashboard
type Dashboard.md

# Show folder structure
ls AI_Employee_Vault/
```

---

### Demo 1: Email Workflow (2 min)

```bash
# 1. Give CLI command
qwen "Send email to demo@example.com about AI Employee demo"

# 2. Show task in Inbox
ls Inbox/EMAIL_REQ_*.md

# 3. Run Qwen Reasoning Loop
python qwen_reasoning_loop.py --run-once

# 4. Show Plan created
ls Plans/

# 5. Show draft in Pending_Approval
ls Pending_Approval/

# 6. Approve
move Pending_Approval\*.md Approved/

# 7. Show it was sent
ls Done/email/
```

---

### Demo 2: LinkedIn Workflow (2 min)

```bash
# 1. Give CLI command
qwen "Post on LinkedIn about Hackathon 0"

# 2. Show task in Inbox
ls Inbox/LINKEDIN_REQ_*.md

# 3. Wait for Qwen to process
# 4. Show Plan created
ls Plans/

# 5. Show draft in Pending_Approval
ls Pending_Approval/

# 6. Approve
move Pending_Approval\*.md Approved/

# 7. Show it was posted
ls Done/social/linkedin/
```

---

### Demo 3: Automatic Detection (30 sec)

```bash
# 1. Drop file in Inbox
echo "Process this file" > Inbox/demo.txt

# 2. File Watcher detects
# 3. Qwen processes
# 4. Show result in Done/
```

---

## ✅ FINAL CHECKLIST

### Before Demo

- [ ] All watchers running
- [ ] Credentials configured
- [ ] Test email sent successfully
- [ ] Test LinkedIn post created
- [ ] Dashboard updated
- [ ] Logs showing activity
- [ ] Test suite passing (9/9)

### During Demo

- [ ] Show complete workflow
- [ ] Explain each step
- [ ] Highlight approval process
- [ ] Show logging/audit trail
- [ ] Demonstrate CLI commands
- [ ] Show automatic detection

### After Demo

- [ ] Stop automation gracefully
- [ ] Archive demo files
- [ ] Save logs
- [ ] Document any issues
- [ ] Prepare for judging

---

## 🚀 NEXT STEPS

### Immediate (Before Submission)

1. ✅ Run final test suite
2. ✅ Record demo video (5-10 min)
3. ✅ Prepare GitHub repository
4. ✅ Complete submission form

### Optional (Gold Tier Prep)

1. Add Odoo accounting integration
2. Add Facebook/Instagram watchers
3. Add Twitter/X integration
4. Implement CEO Briefing generation
5. Deploy to cloud VM (24/7)

---

## 📞 SUPPORT

### Documentation Files

- `WORKFLOW_GUIDE.md` - Detailed workflow
- `TALK_TO_QWEN.md` - CLI usage
- `SILVER_TIER_COMPLETE.md` - Final report
- `Company_Handbook.md` - Rules & guidelines

### Quick Help

```bash
# Show CLI help
qwen "help"

# Show status
qwen "What's the status?"

# Show pending
qwen "Show pending approvals"
```

---

**Your AI Employee is Silver Tier complete and hackathon ready! 🎉**

**All systems operational - Ready for demo and submission!**

---

*Generated: 2026-03-07*  
*AI Employee Silver Tier v3.0*  
*Hackathon 0 - Ready for Judging*
