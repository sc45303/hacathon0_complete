# AI Employee - Silver Tier

**Hackathon 0: Personal AI Employee FTEs**  
**Status:** ✅ Silver Tier Complete (8/8 Requirements Met)

---

## 🚀 Quick Start

### **Prerequisites:**
- Python 3.13+
- Node.js v24+
- Gmail API credentials
- LinkedIn API credentials
- Qwen Code subscription

### **Installation:**

```bash
# 1. Clone repository
git clone <your-repo-url>
cd AI_Employee_Vault

# 2. Install Python dependencies
pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client

# 3. Set up credentials
# - Create credentials/gmail_credentials.json (Gmail API)
# - Create credentials/linkedin_credentials.json (LinkedIn API)
# - Create .env file with your API keys

# 4. Run automation
cd scripts
python enhanced_silver_tier_automation.py --continuous
```

---

## 🏗 Architecture

### **System Overview:**

```
┌─────────────────────────────────────────────────────────┐
│                    AI EMPLOYEE                          │
├─────────────────────────────────────────────────────────┤
│  WATCHERS          │  REASONING      │  ACTIONS        │
│  - Gmail           │  - Qwen Code    │  - Gmail API    │
│  - LinkedIn        │  - Plan.md      │  - LinkedIn API │
│  - File System     │  - Skills       │  - MCP Servers  │
└─────────────────────────────────────────────────────────┘
         │                  │                  │
         └──────────────────┼──────────────────┘
                            │
         ┌──────────────────┼──────────────────┐
         │                  │                  │
    Needs_Action/      Plans/          Pending_Approval/
    Done/              Logs/           Approved/
```

### **Folder Structure:**

```
AI_Employee_Vault/
├── Inbox/                      # New tasks arrive here
├── Needs_Action/               # Tasks requiring action
│   └── email/                  # Email action files
├── Plans/                      # Execution plans (Plan.md)
├── Pending_Approval/           # Waiting for human approval
├── Approved/                   # Ready to execute
├── Rejected/                   # Declined actions
├── Done/                       # Completed tasks
│   ├── email/
│   ├── social/linkedin/
│   └── plans/
├── Logs/                       # Audit logs (JSONL)
├── LinkedIn/
│   ├── Scheduled/              # Future scheduled posts
│   ├── Manual/                 # Immediate manual posts
│   └── Posted/                 # Published posts archive
├── Dashboard.md                # Real-time status
├── Company_Handbook.md         # Rules and workflows
└── scripts/
    ├── gmail_watcher_enhanced.py    # Gmail watcher
    ├── linkedin_scheduler_enhanced.py # LinkedIn scheduler
    ├── qwen_reasoning_loop.py       # Qwen reasoning
    ├── qwen_skill_registry.py       # Agent skills
    ├── approval_workflow.py         # Approval processor
    └── enhanced_silver_tier_automation.py # Master script
```

---

## ✨ Features

### **Silver Tier Requirements (8/8 Complete):**

1. ✅ **All Bronze Requirements**
   - Dashboard.md and Company_Handbook.md
   - Basic folder structure
   - Qwen reading/writing to vault

2. ✅ **Two or More Watchers**
   - Gmail Watcher (every 2 min)
   - LinkedIn Scheduler (every 1 min)

3. ✅ **LinkedIn Auto-Posting**
   - Daily scheduled posts (9 AM)
   - Manual immediate posts
   - Post templates

4. ✅ **Qwen Reasoning Loop**
   - Creates Plan.md files
   - Step-by-step execution
   - Every 30 seconds

5. ✅ **MCP Servers**
   - Gmail API integration
   - LinkedIn API integration
   - Real email sending and posting

6. ✅ **Approval Workflow**
   - Human-in-the-loop for all actions
   - Pending_Approval/ folder
   - Every 60 seconds

7. ✅ **Scheduling**
   - Continuous automation
   - Windows Task Scheduler compatible
   - Cron compatible

8. ✅ **Agent Skills**
   - All functionality as skills
   - File management skills
   - Communication skills
   - Business logic skills

---

## 🎯 Usage

### **Start Automation:**

```bash
cd scripts

# Start all components
python enhanced_silver_tier_automation.py --continuous

# Or run individual components
python gmail_watcher_enhanced.py --continuous
python linkedin_scheduler_enhanced.py --continuous
python qwen_reasoning_loop.py --continuous
python approval_workflow.py --continuous
```

### **Qwen CLI Commands:**

```bash
# Send email
qwen "Send email to test@example.com about Meeting with message Tomorrow at 3 PM"

# Post on LinkedIn
qwen "Post on LinkedIn about AI trends"

# Check status
qwen "What's the current status?"
qwen "Show me pending approvals"
```

### **Manual LinkedIn Post:**

```bash
# Create manual post
python linkedin_scheduler_enhanced.py --manual "Your post content here #AI"

# Move to Pending_Approval
move LinkedIn\Manual\*.md Pending_Approval\

# Approve (move to Approved/)
move Pending_Approval\*.md Approved\

# Wait 60 seconds - Posted!
```

---

## 🔒 Security

### **Credentials:**

- **NEVER** commit `.env` files
- Store credentials in environment variables
- Use secrets manager for sensitive data
- Rotate credentials monthly

### **Human-in-the-Loop:**

- All email sends require approval
- All LinkedIn posts require approval
- Approval files in `Pending_Approval/` folder
- Move to `Approved/` to execute

### **Audit Trail:**

- All actions logged to `Logs/YYYY-MM-DD.jsonl`
- Dashboard tracks all activity
- Searchable logs

---

## 🧪 Testing

### **Test Email Sending:**

```bash
# Send test email
qwen "Send email to your-email@gmail.com about Test with message Testing AI Employee"

# Check Gmail Sent folder
# Verify email received
```

### **Test LinkedIn Posting:**

```bash
# Create manual post
python linkedin_scheduler_enhanced.py --manual "Test post #AI #Testing"

# Move for processing
move LinkedIn\Manual\*.md Pending_Approval\

# Approve and post
move Pending_Approval\*.md Approved\

# Check LinkedIn for live post
```

### **Test Gmail Watcher:**

```bash
# Run diagnostic
python gmail_watcher_enhanced.py --diagnostic

# Should show: Found X new emails
```

---

## 📊 Silver Tier Verification

**Read:** `SILVER_TIER_COMPLETE.md` for complete verification report.

**All 8 Silver Tier requirements met and tested with:**
- ✅ Real email sent (Message ID: 19cd3cd4100dfb92)
- ✅ Real LinkedIn post published (Post ID: 7436836524870201344)
- ✅ 10 emails detected by Gmail watcher
- ✅ Plans created automatically
- ✅ Approvals processed correctly
- ✅ All actions logged

---

## 🎥 Demo Video

**Watch demo:** [YouTube Link - Coming Soon]

**Video covers:**
1. Gmail Watcher detecting emails
2. Qwen CLI sending emails
3. LinkedIn auto-posting
4. Approval workflow
5. Silver Tier features

---

## 📝 Tier Declaration

**Declared Tier:** ✅ **Silver Tier**

**Requirements Met:** 8/8 (100%)

**Test Results:**
- Email Sending: ✅ Working
- LinkedIn Posting: ✅ Working
- Gmail Watcher: ✅ Working
- Qwen Reasoning: ✅ Working
- Approval Workflow: ✅ Working
- Agent Skills: ✅ Working

---

## 🤝 Contributing

This is a hackathon project. Feel free to fork and enhance!

---

## 📄 License

MIT License - See LICENSE file

---

## 🙏 Acknowledgments

- Hackathon 0: Personal AI Employee FTEs
- Qwen Code for reasoning engine
- Gmail API for email sending
- LinkedIn API for social posting

---

**Built with ❤️ for Hackathon 0**  
*Silver Tier Complete - Ready for Production*
