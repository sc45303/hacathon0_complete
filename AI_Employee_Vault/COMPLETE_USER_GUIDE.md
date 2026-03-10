# 🎓 COMPLETE AI EMPLOYEE USER GUIDE

**Your Personal AI Employee - Silver Tier**

---

## 📚 TABLE OF CONTENTS

1. [What You Built](#what-you-built)
2. [Complete Architecture](#complete-architecture)
3. [How To Run](#how-to-run)
4. [How To Send Email](#how-to-send-email)
5. [How To Post LinkedIn](#how-to-post-linkedin)
6. [Daily Automated LinkedIn](#daily-automated-linkedin)
7. [Complete Workflow Diagram](#complete-workflow-diagram)
8. [Hackathon Summary](#hackathon-summary)
9. [Next Steps](#next-steps)

---

## 🎯 WHAT YOU BUILT

### **AI Employee - Personal Digital Assistant**

An autonomous AI agent that:
- ✅ Processes emails automatically (Gmail API)
- ✅ Posts to LinkedIn automatically (LinkedIn API)
- ✅ Creates action plans (Qwen AI reasoning)
- ✅ Requires human approval (Safety first!)
- ✅ Works 24/7 with complete audit trail
- ✅ Follows Silver Tier architecture

### **Key Features:**

| Feature | Status | Technology |
|---------|--------|------------|
| Email Sending | ✅ Working | Gmail API (OAuth2) |
| LinkedIn Posting | ✅ Working | LinkedIn API (OAuth2) |
| AI Reasoning | ✅ Working | Qwen Code |
| Approval Workflow | ✅ Working | Human-in-the-Loop |
| Audit Logging | ✅ Working | JSONL logs |
| File Management | ✅ Working | Vault folders |

---

## 🏗️ COMPLETE ARCHITECTURE

### **System Components:**

```
┌─────────────────────────────────────────────────────────┐
│                    AI EMPLOYEE SYSTEM                    │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────┐  │
│  │   WATCHERS   │    │     BRAIN    │    │  MCP     │  │
│  │              │    │              │    │  SERVERS │  │
│  │ • Gmail      │───▶│ • Qwen Code  │───▶│ • Email  │  │
│  │ • Files      │    │ • Reasoning  │    │ • LinkedIn│  │
│  │ • Schedule   │    │ • Planning   │    │ • Files  │  │
│  └──────────────┘    └──────────────┘    └──────────┘  │
│         │                   │                  │         │
│         ▼                   ▼                  ▼         │
│  ┌──────────────────────────────────────────────────┐   │
│  │              VAULT FOLDERS                        │   │
│  │                                                   │   │
│  │  Inbox/ → Plans/ → Needs_Action/ →               │   │
│  │  Pending_Approval/ → Approved/ → Done/ → Logs/   │   │
│  └──────────────────────────────────────────────────┘   │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### **Folder Structure:**

```
AI_Employee_Vault/
├── Inbox/                    # New tasks arrive here
├── Plans/                    # AI-generated action plans
├── Needs_Action/             # Tasks being processed
├── Pending_Approval/         # Waiting for your approval
├── Approved/                 # Approved actions (ready to execute)
├── Rejected/                 # Rejected actions
├── Done/                     # Completed tasks
│   ├── email/               # Sent emails
│   ├── social/linkedin/     # Posted LinkedIn updates
│   └── approvals/           # Processed approvals
├── Logs/                     # Audit logs (JSONL)
├── scripts/                  # Python scripts
│   ├── qwen_reasoning_loop.py
│   ├── approval_workflow.py
│   ├── linkedin_post_api.py
│   └── gmail_send_real.py
└── credentials/              # API tokens (secure!)
    ├── gmail_token.json
    └── linkedin_token.json
```

---

## 🚀 HOW TO RUN

### **Option 1: Full Automation (Recommended)**

Start all components at once:

```bash
# Go to scripts folder
cd AI_Employee_Vault/scripts

# Start the complete system
python silver_tier_automation.py --continuous
```

**What this runs:**
- Qwen Reasoning Loop (every 30 seconds)
- Approval Processor (every 60 seconds)
- Gmail Watcher (every 2 minutes)
- File Watcher (event-driven)
- LinkedIn Scheduler (daily at 9 AM)

**Stop with:** `Ctrl+C`

---

### **Option 2: Individual Components**

Run specific components as needed:

```bash
cd AI_Employee_Vault/scripts

# Just Qwen reasoning (processes Inbox tasks)
python qwen_reasoning_loop.py --continuous

# Just approval processor (executes approved actions)
python approval_workflow.py --continuous

# Just Gmail watcher (monitors email)
python gmail_watcher.py --continuous

# Just LinkedIn scheduler (daily posts)
python linkedin_scheduler.py --continuous
```

---

### **Option 3: CLI Commands (Quick Tasks)**

Use natural language commands:

```bash
cd AI_Employee_Vault/scripts

# Send email
python qwen_employee.py "Send email to test@example.com about Meeting tomorrow at 3 PM"

# Post LinkedIn
python qwen_employee.py "Post on LinkedIn about AI automation trends"

# Check status
python qwen_employee.py "What's the current status?"
```

---

## 📧 HOW TO SEND EMAIL

### **Method 1: CLI Command (Easiest)**

```bash
cd AI_Employee_Vault/scripts

# Quick email
python qwen_employee.py "Send email to mygamingchanal786@gmail.com about Test Subject with message Hello this is a test"

# The system will:
# 1. Create task in Inbox/
# 2. Qwen processes it (30 seconds)
# 3. Creates draft in Pending_Approval/
# 4. You approve (move to Approved/)
# 5. Email sent automatically!
```

---

### **Method 2: Create Task File Manually**

```bash
# Create email request file
notepad Inbox\MY_EMAIL.md
```

**Content:**
```markdown
---
type: email_request
to: recipient@example.com
subject: Your Subject Here
priority: medium
---

# Email Content

Write your email message here...

---
## Approval Instructions
Move to Approved/ to send
```

**Then:**
1. Wait 30 seconds (Qwen processes)
2. Check Pending_Approval/ for draft
3. Review the draft
4. Move to Approved/ to send
5. Email sent automatically!

---

### **Method 3: Direct Draft (Skip Qwen)**

```bash
# Create draft directly in Pending_Approval/
notepad Pending_Approval\DIRECT_EMAIL.md
```

**Content:**
```markdown
---
type: email_draft
to: recipient@example.com
subject: Your Subject
created: 2026-03-09T15:00:00
status: pending_approval
---

# Email Message

Write your full email content here...

---
## Approval Instructions
Move to Approved/ to send
```

**Then:**
1. Move to Approved/
2. Wait 60 seconds
3. Email sent!

---

### **Verify Email Sent:**

```bash
# 1. Check Gmail inbox
# Go to: gmail.com
# Login: mygamingchanal786@gmail.com
# Look for your email

# 2. Check logs
type ..\Logs\*.jsonl | findstr "email_sent"

# 3. Check Done folder
dir ..\Done\email
```

---

## 💼 HOW TO POST LINKEDIN

### **Method 1: CLI Command (Easiest)**

```bash
cd AI_Employee_Vault/scripts

# Quick post
python qwen_employee.py "Post on LinkedIn about AI automation with hashtags AI Automation Innovation"

# The system will:
# 1. Create task in Inbox/
# 2. Qwen processes it (30 seconds)
# 3. Creates post draft in Pending_Approval/
# 4. You approve (move to Approved/)
# 5. Posted to LinkedIn automatically!
```

---

### **Method 2: Create Post File Manually**

```bash
# Create LinkedIn request
notepad Inbox\MY_LINKEDIN_POST.md
```

**Content:**
```markdown
---
type: linkedin_request
post_type: announcement
hashtags: ['AI', 'Automation', 'Tech']
priority: medium
---

# LinkedIn Post Content

Write your LinkedIn post here...

Include hashtags at the end:
#AI #Automation #Tech

---
## Approval Instructions
Move to Approved/ to post
```

**Then:**
1. Wait 30 seconds (Qwen processes)
2. Check Pending_Approval/ for draft
3. Review the draft
4. Move to Approved/ to post
5. Posted to LinkedIn!

---

### **Method 3: Direct Draft (Skip Qwen)**

```bash
# Create draft directly
notepad Pending_Approval\DIRECT_LINKEDIN.md
```

**Content:**
```markdown
---
type: linkedin_post_draft
post_type: announcement
created: 2026-03-09T15:00:00
status: pending_approval
hashtags: ['AI', 'Automation']
---

# LinkedIn Post

🎉 Your LinkedIn post content here!

Make it engaging and professional.

#AI #Automation

---
## Approval Instructions
Move to Approved/ to post
```

**Then:**
1. Move to Approved/
2. Wait 60 seconds
3. Posted to LinkedIn!

---

### **Verify LinkedIn Post:**

```bash
# 1. Check LinkedIn profile
# Go to: linkedin.com
# Go to your profile
# Look for new post

# 2. Check logs
type ..\Logs\*.jsonl | findstr "linkedin_posted"

# 3. Check Done folder
dir ..\Done\social\linkedin
```

---

## 📅 DAILY AUTOMATED LINKEDIN

### **How It Works:**

The LinkedIn Scheduler runs **daily at 9:00 AM** and:
1. Checks for scheduled posts
2. Generates content from vault
3. Creates post drafts
4. Waits for approval (or auto-posts if configured)
5. Posts to LinkedIn

---

### **Setup Daily Automation:**

#### **Step 1: Enable Scheduler**

```bash
cd AI_Employee_Vault/scripts

# Edit scheduler config
notepad ..\linkedin\config.json
```

**Content:**
```json
{
  "scheduler": {
    "enabled": true,
    "post_time": "09:00",
    "timezone": "UTC",
    "auto_post": false,
    "require_approval": true
  },
  "content": {
    "generate_daily": true,
    "topics": ["AI", "Automation", "Business", "Tech"],
    "hashtags": ["AI", "Automation", "Innovation"]
  }
}
```

---

#### **Step 2: Create Content Templates**

```bash
# Create templates folder
mkdir ..\linkedin\templates

# Create template file
notepad ..\linkedin\templates\daily_post.md
```

**Content:**
```markdown
# Daily AI Insights - {{date}}

Today's insight about {{topic}}:

{{content}}

What are your thoughts on this?

#AI #Automation #DailyInsights
```

---

#### **Step 3: Start Scheduler**

```bash
# Start LinkedIn scheduler (runs in background)
python linkedin_scheduler.py --daily --auto

# Or add to Windows Task Scheduler
# Runs every day at 9 AM automatically
```

---

#### **Step 4: Windows Task Scheduler Setup**

1. Open **Task Scheduler**
2. Create **Basic Task**
3. Name: "AI Employee LinkedIn Daily"
4. Trigger: **Daily at 9:00 AM**
5. Action: **Start a program**
6. Program: `python.exe`
7. Arguments: `linkedin_scheduler.py --daily`
8. Start in: `C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts`

**Now it posts automatically every day!**

---

### **If You Don't Create Manual Post:**

The scheduler will:
1. **Generate content automatically** from templates
2. **Create draft** in Pending_Approval/
3. **Wait for approval** (if require_approval: true)
4. **Post automatically** (if auto_post: true)

**You control:**
- `auto_post: false` → Must approve manually
- `auto_post: true` → Posts automatically at 9 AM

---

## 🔄 COMPLETE WORKFLOW DIAGRAM

### **Email Workflow:**

```
┌─────────────┐
│ 1. INBOX/   │ ← Email request created
│ EMAIL.md    │   (CLI or manual)
└──────┬──────┘
       │
       ▼ (Qwen reads - 30 sec)
┌─────────────┐
│ 2. PLANS/   │ ← Plan.md created
│ PLAN.md     │   (4 execution steps)
└──────┬──────┘
       │
       ▼ (Execute steps)
┌─────────────┐
│ 3. NEEDS_   │ ← File moved here
│ ACTION/     │   (Being processed)
└──────┬──────┘
       │
       ▼ (Create draft)
┌─────────────┐
│ 4. PENDING_ │ ← Draft created
│ APPROVAL/   │   (Waiting for you)
│ EMAIL_DRAFT │
└──────┬──────┘
       │
       ▼ (YOU approve - move to Approved/)
┌─────────────┐
│ 5. APPROVED/│ ← You moved it here
│ EMAIL_DRAFT │   (Ready to execute)
└──────┬──────┘
       │
       ▼ (Approval Processor - 60 sec)
┌─────────────┐
│ 6. MCP      │ ← Gmail API called
│ EXECUTION   │   (Real email sent)
└──────┬──────┘
       │
       ▼ (Email delivered)
┌─────────────┐
│ 7. DONE/    │ ← File archived
│ email/      │   (Completed)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ 8. LOGS/    │ ← Action logged
│ 2026-03-09  │   (Audit trail)
└─────────────┘
```

---

### **LinkedIn Workflow:**

```
┌─────────────┐
│ 1. INBOX/   │ ← LinkedIn request
│ LINKEDIN.md │   (CLI or manual)
└──────┬──────┘
       │
       ▼ (Qwen reads - 30 sec)
┌─────────────┐
│ 2. PLANS/   │ ← Plan.md created
│ PLAN.md     │   (4 execution steps)
└──────┬──────┘
       │
       ▼ (Execute steps)
┌─────────────┐
│ 3. NEEDS_   │ ← File moved here
│ ACTION/     │   (Being processed)
└──────┬──────┘
       │
       ▼ (Create draft)
┌─────────────┐
│ 4. PENDING_ │ ← Draft created
│ APPROVAL/   │   (Waiting for you)
│ POST.md     │
└──────┬──────┘
       │
       ▼ (YOU approve - move to Approved/)
┌─────────────┐
│ 5. APPROVED/│ ← You moved it here
│ POST.md     │   (Ready to execute)
└──────┬──────┘
       │
       ▼ (Approval Processor - 60 sec)
┌─────────────┐
│ 6. MCP      │ ← LinkedIn API called
│ EXECUTION   │   (Real post published)
└──────┬──────┘
       │
       ▼ (Post visible on LinkedIn)
┌─────────────┐
│ 7. DONE/    │ ← File archived
│ social/     │   (Completed)
│ linkedin/   │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ 8. LOGS/    │ ← Action logged
│ 2026-03-09  │   (Audit trail)
└─────────────┘
```

---

## 📊 HACKATHON SUMMARY

### **What You Built (Hackathon 0):**

#### **Silver Tier AI Employee:**

✅ **Complete System:**
- Email automation (Gmail API)
- LinkedIn automation (LinkedIn API)
- AI reasoning (Qwen Code)
- Approval workflow (Human-in-the-Loop)
- Audit logging (Complete trail)

✅ **Files Created:**
```
scripts/
  ├── qwen_reasoning_loop.py      # AI reasoning
  ├── approval_workflow.py         # Approval processor
  ├── qwen_employee.py             # CLI interface
  ├── qwen_skill_registry.py       # 18 Agent Skills
  ├── linkedin_post_api.py         # LinkedIn API
  ├── gmail_send_real.py           # Gmail API
  ├── silver_tier_automation.py    # Master orchestrator
  └── ... (more scripts)

AI_Employee_Vault/
  ├── Inbox/                       # Task intake
  ├── Plans/                       # AI plans
  ├── Pending_Approval/            # Approval queue
  ├── Approved/                    # Ready to execute
  ├── Done/                        # Completed
  └── Logs/                        # Audit logs
```

✅ **Features Working:**
- ✅ Send emails via Gmail API
- ✅ Post LinkedIn via LinkedIn API
- ✅ Qwen AI reasoning
- ✅ Human approval required
- ✅ Complete file workflow
- ✅ Comprehensive logging
- ✅ Daily LinkedIn scheduler
- ✅ CLI natural language interface

---

### **Hackathon Requirements Met:**

| Requirement | Status | Evidence |
|-------------|--------|----------|
| **Functionality** | ✅ Complete | Email + LinkedIn working |
| **Silver Tier** | ✅ Complete | All workflow folders used |
| **AI Reasoning** | ✅ Working | Qwen processes tasks |
| **Human-in-Loop** | ✅ Working | Approval required |
| **Logging** | ✅ Working | All actions logged |
| **Security** | ✅ Working | OAuth2, no hardcoded creds |
| **Documentation** | ✅ Complete | Multiple guides created |

---

### **Test Results:**

```
✅ Email Test: SENT (mygamingchanal786@gmail.com)
✅ LinkedIn Test: POSTED (urn:li:share:7436724385735987200)
✅ Workflow Test: COMPLETE (Inbox → Done)
✅ Approval Test: WORKING (HITL enforced)
✅ API Test: SUCCESS (Both APIs working)
```

---

## 🎯 NEXT STEPS

### **For Hackathon Submission:**

#### **1. Record Demo Video (5-10 minutes)**

**Show:**
- ✅ System overview (architecture)
- ✅ Send email (CLI command → inbox)
- ✅ Post LinkedIn (CLI command → LinkedIn)
- ✅ Approval workflow (Pending → Approved → Done)
- ✅ Logs and audit trail
- ✅ Daily scheduler setup

**Tools:**
- OBS Studio (free screen recording)
- Or Windows Game Bar (Win+G)

---

#### **2. Prepare GitHub Repository**

```bash
# Create README.md with:
# - Project overview
# - Setup instructions
# - Usage examples
# - Architecture diagram
# - Test results
# - Security notes

# Add .gitignore:
credentials/
Logs/
*.pyc
__pycache__/
.env
```

---

#### **3. Submit to Hackathon**

**Submit here:** https://forms.gle/JR9T1SJq5rmQyGkGA

**Include:**
- ✅ GitHub repository link
- ✅ Demo video link (YouTube/Drive)
- ✅ README with setup instructions
- ✅ Security disclosure
- ✅ Tier declaration (Silver)

---

### **After Submission (Next Hackathon Work):**

#### **Gold Tier Features:**
- Odoo accounting integration
- Facebook/Instagram posting
- Twitter (X) integration
- Browser automation (Playwright)
- Advanced error recovery

#### **Platinum Tier Features:**
- Cloud deployment (AWS/Oracle)
- Cloud/Local split
- Always-on watchers
- Multi-agent coordination
- A2A messaging

---

## 📝 QUICK REFERENCE

### **Common Commands:**

```bash
# Start full system
cd AI_Employee_Vault/scripts
python silver_tier_automation.py --continuous

# Send email
python qwen_employee.py "Send email to test@example.com about Meeting"

# Post LinkedIn
python qwen_employee.py "Post on LinkedIn about AI trends"

# Check status
python qwen_employee.py "What's the status?"

# Run approval processor
python approval_workflow.py --continuous

# Test email
python test_real_email.py

# Test LinkedIn
python linkedin_post_api.py
```

---

### **Important Folders:**

```
Pending_Approval/    ← Review and approve here
Approved/           ← Ready to execute (auto-processes)
Done/               ← Completed tasks
Logs/               ← Check what happened
```

---

### **Troubleshooting:**

**Email not sent?**
```bash
# Check credentials
dir ..\credentials\gmail_token.json

# Check logs
type ..\Logs\*.jsonl | findstr "email"
```

**LinkedIn not posted?**
```bash
# Check credentials
type ..\credentials\linkedin_token.json

# Check logs
type ..\Logs\*.jsonl | findstr "linkedin"
```

**Qwen not processing?**
```bash
# Run manually
python qwen_reasoning_loop.py --run-once
```

---

## ✅ CONCLUSION

### **You Have Built:**

✅ A complete AI Employee system  
✅ Real email sending (Gmail API)  
✅ Real LinkedIn posting (LinkedIn API)  
✅ Silver Tier compliant workflow  
✅ Human-in-the-loop approval  
✅ Comprehensive audit logging  
✅ Daily automation scheduler  

### **Ready For:**

✅ Hackathon submission  
✅ Production use  
✅ Extension to Gold/Platinum tiers  

---

**🎉 CONGRATULATIONS! YOU'VE BUILT A PRODUCTION-READY AI EMPLOYEE! 🎉**

---

*Generated: 2026-03-09 15:00 PM*  
*AI Employee Silver Tier*  
*Complete User Guide*
