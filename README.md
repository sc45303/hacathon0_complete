# AI Employee - Gold Tier

**Hackathon 0: Personal AI Employee FTEs**  
**Status:** ✅ **Gold Tier Complete** (10/10 Requirements Met)  
**Standout Feature:** Monday Morning CEO Briefing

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

### **Gold Tier Requirements (10/10 Complete):**

1. ✅ **All Silver Requirements**
   - Dashboard.md and Company_Handbook.md
   - Basic folder structure
   - Gmail + LinkedIn watchers
   - Qwen reasoning with Plan.md files
   - Gmail + LinkedIn MCP servers
   - Approval workflow
   - Continuous scheduling
   - Agent Skills

2. ✅ **Full Cross-Domain Integration**
   - Personal: Gmail, WhatsApp, Tasks
   - Business: LinkedIn, Twitter, Facebook, Instagram
   - Unified dashboard and reporting

3. ✅ **Twitter (X) Integration**
   - Post tweets via Twitter API v2
   - Post tweet threads
   - Generate Twitter summaries
   - Approval workflow

4. ✅ **Facebook/Instagram Integration**
   - Monitor Facebook messages
   - Monitor Facebook/Instagram comments
   - Monitor Instagram mentions
   - Generate activity summaries

5. ✅ **Multiple MCP Servers**
   - Gmail API
   - LinkedIn API
   - Twitter API v2
   - Facebook Graph API
   - Instagram Graph API

6. ✅ **Weekly CEO Briefing Generation** ⭐ **STANDOUT FEATURE**
   - Automatic Monday morning briefings
   - Revenue tracking and target progress
   - Task completion metrics
   - Social media activity summary
   - Bottleneck identification
   - Upcoming deadlines
   - Actionable recommendations

7. ✅ **Error Recovery & Graceful Degradation**
   - Exponential backoff retry logic
   - Circuit breaker pattern
   - Queue-based recovery
   - Failed action archiving

8. ✅ **Comprehensive Audit Logging**
   - JSONL log format
   - All actions logged
   - Searchable and queryable

9. ✅ **Ralph Wiggum Persistence Loop**
   - Autonomous task completion
   - Multi-iteration processing
   - Completion detection
   - Progress reports

10. ✅ **All AI Functionality as Agent Skills**
    - File management skills
    - Communication skills
    - Business logic skills
    - Social media skills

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

## 📊 Gold Tier Verification

**Read:** `AI_Employee_Vault/GOLD_TIER_COMPLETE.md` for complete verification report.

**All 10 Gold Tier requirements met with:**
- ✅ Twitter/X integration (posting + summaries)
- ✅ Facebook/Instagram integration (monitoring + summaries)
- ✅ CEO Briefing generation (automatic Monday briefings)
- ✅ Error recovery (retry + circuit breaker)
- ✅ Ralph Wiggum loop (autonomous completion)
- ✅ Comprehensive audit logging (JSONL format)

**Standout Feature:** Monday Morning CEO Briefing
- Automatically generates every Monday at 8 AM
- Tracks revenue, tasks, social media, bottlenecks
- Provides actionable recommendations
- Updates Dashboard.md automatically

**Real Tests Passed:**
- ✅ Email sent: mygamingchanal786@gmail.com (Message ID: 19cd3cd4100dfb92)
- ✅ LinkedIn post published: Post ID 7436836524870201344
- ✅ Twitter poster tested and working
- ✅ Facebook/Instagram watcher tested and working
- ✅ CEO Briefing generation tested and working
- ✅ Error recovery tested (retry + circuit breaker)
- ✅ Ralph Wiggum loop tested and working

---

## 🎥 Demo Video

**Watch demo:** [YouTube Link - Coming Soon]

**Video covers:**
1. Gmail Watcher detecting emails
2. Qwen CLI sending emails
3. LinkedIn auto-posting
4. Twitter/X posting
5. Facebook/Instagram monitoring
6. CEO Briefing generation
7. Error recovery
8. Ralph Wiggum loop
9. Gold Tier features

---

## 📝 Tier Declaration

**Declared Tier:** ✅ **Gold Tier**

**Requirements Met:** 10/10 (100%)

**Test Results:**
- Email Sending: ✅ Working
- LinkedIn Posting: ✅ Working
- Twitter Posting: ✅ Working
- Facebook/Instagram Watcher: ✅ Working
- Gmail Watcher: ✅ Working
- Qwen Reasoning: ✅ Working
- Approval Workflow: ✅ Working
- CEO Briefing Generation: ✅ Working
- Error Recovery: ✅ Working
- Ralph Wiggum Loop: ✅ Working
- Agent Skills: ✅ Working

**Standout Feature:** Monday Morning CEO Briefing ✅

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
