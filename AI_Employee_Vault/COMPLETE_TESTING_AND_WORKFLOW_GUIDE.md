# 🎓 COMPLETE AI EMPLOYEE TESTING & WORKFLOW GUIDE

**Hackathon 0: Personal AI Employee FTEs**
**Tier:** Gold (100% Complete)
**Generated:** March 29, 2026

---

## 📚 TABLE OF CONTENTS

1. [Quick Start - Run Everything](#quick-start---run-everything)
2. [Complete Testing Guide](#complete-testing-guide)
3. [Workflow Explanation](#workflow-explanation)
4. [What's Automated vs Manual](#whats-automated-vs-manual)
5. [Tier Progression](#tier-progression)
6. [Commands Reference](#commands-reference)

---

## 🚀 QUICK START - RUN EVERYTHING

### **Step 1: Check Odoo is Running**

```powershell
# Open PowerShell
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts

# Check Odoo containers
docker ps --filter name=odoo
```

**Expected Output:**
```
CONTAINER ID   IMAGE         STATUS          PORTS
odoo           odoo:19.0     Up 4 hours      0.0.0.0:8069->8069/tcp
odoo-db        postgres:15   Up 4 hours      5432/tcp
```

✅ **If you see this, Odoo is running!**

---

### **Step 2: Start Gold Tier Orchestrator (ALL AUTOMATION)**

```powershell
# Start ALL automation at once
python gold_tier_orchestrator.py --start
```

**What This Does:**
- Starts 11 components automatically
- Gmail Watcher (checks every 2 min)
- LinkedIn Scheduler (posts daily at 9 AM)
- Twitter Poster (posts automatically)
- Facebook/Instagram Watcher (checks every 5 min)
- Qwen Reasoning Loop (thinks every 30 sec)
- Approval Processor (checks every 1 min)
- Plan Executor (executes plans every 30 sec)
- CEO Briefing Generator (scheduled for Mondays)
- Error Recovery (monitors every hour)
- Odoo Integration (revenue tracking)
- Ralph Wiggum Loop (keeps working until tasks complete)

**Expected Output:**
```
STARTING Gold Tier AI Employee Orchestrator
Started gmail_watcher (PID: XXXX)
Started linkedin_scheduler (PID: XXXX)
Started twitter_poster (PID: XXXX)
Started facebook_instagram_watcher (PID: XXXX)
... (11 components total)
Started 11 components
```

**Let it run!** It will keep working until you press `Ctrl+C`

---

### **Step 3: Test Individual Features**

Open a **NEW PowerShell window** and run these tests:

---

## ✅ COMPLETE TESTING GUIDE

### **Test 1: Odoo Connection (Accounting)**

```powershell
cd AI_Employee_Vault\scripts
python odoo_integration.py --test-connection
```

**Expected Output:**
```
✅ Connected to Odoo!
```

**What This Means:** Your AI can now track invoices and revenue!

---

### **Test 2: Generate Revenue Report**

```powershell
python odoo_integration.py --revenue-report
```

**Expected Output:**
```
✅ Report generated: C:\...\Briefings\revenue_report_20260329.md
```

**View Report:**
```powershell
type ..\Briefings\revenue_report_*.md
```

**What This Means:** Your AI can generate financial reports for CEO briefings!

---

### **Test 3: Gmail Watcher (Email Monitoring)**

```powershell
python gmail_watcher.py --once
```

**Expected Output:**
```
✅ Loaded Gmail credentials
✅ Authenticated with Gmail
✅ Retrieved X new emails
✅ Created X action files
```

**Check Created Files:**
```powershell
cd ..
dir Needs_Action\email\
type Needs_Action\email\EMAIL_*.md
```

**What This Means:** Your AI is reading your emails and creating action items!

---

### **Test 4: Facebook/Instagram Watcher**

```powershell
cd scripts
python facebook_instagram_watcher.py --once
```

**Expected Output:**
```
✅ Loaded Facebook/Instagram credentials
✅ Retrieved X Facebook messages
✅ Created X action files
```

**Check Created Files:**
```powershell
cd ..
dir Needs_Action\social\
type Needs_Action\social\FACEBOOK_*.md
```

**What This Means:** Your AI is monitoring social media messages!

---

### **Test 5: Twitter Post Generation**

```powershell
cd scripts
python twitter_poster.py --test-generate
```

**Expected Output:**
```
✅ Tweet generated: "Your AI-generated tweet content #AI #Business"
```

**What This Means:** Your AI can create tweets from vault content!

---

### **Test 6: LinkedIn Connection**

```powershell
python test_linkedin_simple.py
```

**Expected Output:**
```
✅ Loaded LinkedIn credentials
✅ Credentials configured
```

**What This Means:** Your AI can post to LinkedIn!

---

### **Test 7: CEO Briefing Generation**

```powershell
python ceo_briefing_generator.py --type weekly
```

**Expected Output:**
```
✅ CEO Briefing generated: ..\Briefings\CEO_Briefing_*.md
```

**View Briefing:**
```powershell
type ..\Briefings\CEO_Briefing_*.md
```

**What This Means:** Your AI generates weekly business reports!

---

### **Test 8: Check Dashboard**

```powershell
cd ..
type Dashboard.md
```

**What to Look For:**
- Recent activity logs
- Pending tasks count
- Automation status

**What This Means:** Dashboard shows real-time AI Employee status!

---

## 🔄 WORKFLOW EXPLANATION

### **How Your AI Employee Works:**

```
┌─────────────────────────────────────────────────────────┐
│                    AI EMPLOYEE                          │
├─────────────────────────────────────────────────────────┤
│  1. WATCHERS (Senses)                                   │
│     - Gmail Watcher    → Reads emails                   │
│     - Facebook Watcher → Reads messages                 │
│     - File Watcher     → Detects file drops             │
│                                                          │
│  2. REASONING (Brain)                                   │
│     - Qwen reads action files                           │
│     - Creates plans (Plan.md)                           │
│     - Suggests actions                                  │
│                                                          │
│  3. APPROVAL (Human-in-the-Loop)                        │
│     - Creates approval files                            │
│     - YOU approve by moving files                       │
│                                                          │
│  4. EXECUTION (Hands)                                   │
│     - Sends emails                                      │
│     - Posts to social media                             │
│     - Creates invoices in Odoo                          │
│                                                          │
│  5. LOGGING (Memory)                                    │
│     - Logs all actions                                  │
│     - Generates reports                                 │
│     - Updates dashboard                                 │
└─────────────────────────────────────────────────────────┘
```

---

### **Real Example: Email Processing Workflow**

**Step 1: Email Arrives**
```
Your Gmail receives: "Please send invoice for Project X"
```

**Step 2: Gmail Watcher Detects** (every 2 min)
```powershell
# Automatically creates:
Needs_Action/email/EMAIL_invoice_request.md
```

**Step 3: Qwen Reasoning Loop Reads** (every 30 sec)
```powershell
# Reads the email file
# Creates:
Plans/PLAN_create_invoice_project_x.md
```

**Step 4: Approval Workflow** (every 1 min)
```powershell
# Creates:
Pending_Approval/INVOICE_20260329_123456.md
```

**Step 5: YOU Approve**
```powershell
# You move file:
move Pending_Approval\INVOICE_*.md Approved\
```

**Step 6: Auto Executor Acts** (every 30 sec)
```powershell
# Detects approved file
# Calls Odoo: create_invoice()
# Sends email via Gmail API
# Moves to Done/email/
```

**Step 7: Logging**
```powershell
# Logs to:
Logs/2026-03-29.jsonl
# Updates:
Dashboard.md
```

---

## 🤖 WHAT'S AUTOMATED vs MANUAL

### **✅ FULLY AUTOMATED (Runs by itself)**

When you run `python gold_tier_orchestrator.py --start`:

| Component | What It Does | Frequency |
|-----------|--------------|-----------|
| **Gmail Watcher** | Checks for new emails | Every 2 minutes |
| **Facebook Watcher** | Checks FB/IG messages | Every 5 minutes |
| **File Watcher** | Detects file drops | Event-driven |
| **Qwen Reasoning** | Reads action files, creates plans | Every 30 seconds |
| **Approval Processor** | Checks for approvals | Every 1 minute |
| **Plan Executor** | Executes approved plans | Every 30 seconds |
| **Twitter Poster** | Posts scheduled tweets | Every 2 hours |
| **LinkedIn Scheduler** | Posts daily at 9 AM | Daily 9:00 AM |
| **Error Recovery** | Restarts failed components | Every hour |
| **Ralph Wiggum Loop** | Keeps working until done | Continuous |

---

### **⚠️ REQUIRES YOUR APPROVAL (Human-in-the-Loop)**

| Action | What Happens | Your Role |
|--------|--------------|-----------|
| **Sending Emails** | Draft created → You approve → Sent | Move file to Approved/ |
| **Social Posts** | Post drafted → You approve → Posted | Move file to Approved/ |
| **Invoices** | Invoice created → You approve → Sent | Move file to Approved/ |
| **Payments** | Payment drafted → You approve → Sent | Move file to Approved/ |

**Approval Workflow:**
```powershell
# AI creates:
Pending_Approval\EMAIL_draft_*.md

# YOU review and move to:
move Pending_Approval\*.md Approved\

# AI executes and moves to:
Done\email\
```

---

### **📝 MANUAL COMMANDS (You run when needed)**

| Command | Purpose | When to Use |
|---------|---------|-------------|
| `python gold_tier_orchestrator.py --start` | Start all automation | When you want AI to work |
| `python gold_tier_orchestrator.py --stop` | Stop all automation | When you want to pause |
| `python gmail_watcher.py --once` | Test Gmail | To verify Gmail working |
| `python odoo_integration.py --test-connection` | Test Odoo | To verify Odoo connected |
| `python ceo_briefing_generator.py --type weekly` | Generate briefing | On Monday mornings |
| `docker ps --filter name=odoo` | Check Odoo | To verify containers running |

---

## 📊 TIER PROGRESSION

### **🥉 BRONZE TIER (Foundation) - COMPLETE ✅**

**What You Built:**
- Dashboard.md (status display)
- Company_Handbook.md (rules)
- Basic folder structure
- Gmail Watcher (reads emails)
- Qwen reads/writes to vault

**Commands:**
```powershell
# Check Bronze features
type Dashboard.md
type Company_Handbook.md
dir Inbox\
dir Needs_Action\
dir Done\
```

**Automation:**
- ✅ Gmail Watcher checks every 2 minutes
- ✅ Creates action files for new emails
- ✅ Qwen can read and write files

---

### **🥈 SILVER TIER (Functional Assistant) - COMPLETE ✅**

**What You Added:**
- LinkedIn Auto-Posting
- Approval Workflow (HITL)
- MCP Servers (Gmail + LinkedIn APIs)
- Scheduling (cron/Task Scheduler)
- Agent Skills

**Commands:**
```powershell
# Check Silver features
python linkedin_poster.py --test-generate
python approval_workflow.py --status
```

**Automation:**
- ✅ LinkedIn posts daily at 9 AM
- ✅ All emails require approval before sending
- ✅ All social posts require approval
- ✅ Scheduled tasks run automatically

---

### **🥇 GOLD TIER (Autonomous Employee) - COMPLETE ✅**

**What You Added:**
- Odoo Community Accounting (Docker)
- Twitter/X Integration
- Facebook/Instagram Integration
- CEO Briefing Generator
- Error Recovery
- Ralph Wiggum Persistence Loop
- Multiple MCP Servers

**Commands:**
```powershell
# Check Gold features
python odoo_integration.py --test-connection
python twitter_poster.py --test-generate
python facebook_instagram_watcher.py --once
python ceo_briefing_generator.py --type weekly
python gold_tier_orchestrator.py --start
```

**Automation:**
- ✅ All Silver features
- ✅ Revenue tracking via Odoo
- ✅ Multi-platform social media
- ✅ Weekly CEO briefings every Monday
- ✅ Auto-recovery from errors
- ✅ Works until tasks complete (Ralph Loop)

---

### **⬜ PLATINUM TIER (Cloud Executive) - NOT STARTED**

**What You Would Add:**
- Cloud VM deployment (Oracle/AWS)
- Cloud/Local work-zone split
- Vault sync (Git/Syncthing)
- Always-on watchers
- HTTPS for Odoo

**Commands:**
```powershell
# (Future) Deploy to cloud
terraform apply
docker-compose up -d  # On cloud VM
```

---

## 📋 COMMANDS REFERENCE

### **Daily Operations**

```powershell
# Start AI Employee (run once in morning)
cd AI_Employee_Vault\scripts
python gold_tier_orchestrator.py --start

# Stop AI Employee (run at night)
python gold_tier_orchestrator.py --stop

# Check status
python gold_tier_orchestrator.py --status

# Check Odoo
docker ps --filter name=odoo

# Check Dashboard
cd ..
type Dashboard.md
```

---

### **Testing Commands**

```powershell
cd scripts

# Test each component
python gmail_watcher.py --once
python facebook_instagram_watcher.py --once
python twitter_poster.py --test-generate
python test_linkedin_simple.py
python odoo_integration.py --test-connection
python odoo_integration.py --revenue-report
python ceo_briefing_generator.py --type weekly
```

---

### **Manual Actions**

```powershell
# Create manual email draft
qwen "Draft email to client@example.com about Project Update"

# Create manual social post
python linkedin_scheduler_enhanced.py --manual "Your post content #AI"

# Approve pending actions
move Pending_Approval\*.md Approved\

# Check what's pending
dir Pending_Approval\
```

---

### **Monitoring Commands**

```powershell
# View recent logs
type Logs\2026-03-29.jsonl

# View action files
dir Needs_Action\
type Needs_Action\email\*.md

# View completed tasks
dir Done\email\
dir Done\social\

# View briefings
dir Briefings\
type Briefings\CEO_Briefing_*.md
```

---

## 🎯 COMPLETE WORKFLOW DEMO

### **Scenario: Client Asks for Invoice**

**1. Email Arrives**
```
From: client@example.com
Subject: Invoice Request
Message: "Please send invoice for Project X - $2000"
```

**2. Gmail Watcher Detects** (automatic, every 2 min)
```powershell
# Creates file:
Needs_Action/email/EMAIL_invoice_request.md
```

**3. Qwen Reads & Plans** (automatic, every 30 sec)
```powershell
# Reads email
# Creates plan:
Plans/PLAN_invoice_project_x.md
```

**4. Approval Created** (automatic)
```powershell
# Creates:
Pending_Approval/INVOICE_20260329_123456.md
```

**5. YOU Approve** (manual)
```powershell
# Review the file
type Pending_Approval\INVOICE_*.md

# Approve by moving
move Pending_Approval\INVOICE_*.md Approved\
```

**6. Auto Executor Acts** (automatic, within 30 sec)
```powershell
# Calls Odoo: create_invoice("Client", "email", 2000, "Project X")
# Sends email with invoice PDF
# Moves to Done/email/
```

**7. Logged & Reported** (automatic)
```powershell
# Logged to:
Logs/2026-03-29.jsonl

# Included in next CEO Briefing:
Briefings/CEO_Briefing_*.md
```

---

## ✅ TESTING CHECKLIST

Run these in order to verify everything works:

```powershell
cd AI_Employee_Vault\scripts

# 1. Check Odoo
docker ps --filter name=odoo
python odoo_integration.py --test-connection

# 2. Test Gmail
python gmail_watcher.py --once

# 3. Test Facebook
python facebook_instagram_watcher.py --once

# 4. Test Twitter
python twitter_poster.py --test-generate

# 5. Test LinkedIn
python test_linkedin_simple.py

# 6. Test Revenue Report
python odoo_integration.py --revenue-report

# 7. Test CEO Briefing
python ceo_briefing_generator.py --type weekly

# 8. Start Full Automation
python gold_tier_orchestrator.py --start

# Let it run for 1 minute, then check:
# - Open new PowerShell window
# - Check Dashboard
cd ..
type Dashboard.md
```

---

## 🎉 CONGRATULATIONS!

You now have a **fully functional Gold Tier AI Employee** that:

✅ Monitors emails 24/7
✅ Watches social media messages
✅ Creates action items automatically
✅ Requires your approval for sensitive actions
✅ Sends emails and posts to social media
✅ Tracks revenue with Odoo
✅ Generates weekly CEO briefings
✅ Recovers from errors automatically
✅ Works until tasks are complete

**Next Step:** Record a demo video showing all these features working!

---

*Complete Testing & Workflow Guide*
*Gold Tier AI Employee - Hackathon 0*
*March 29, 2026*
