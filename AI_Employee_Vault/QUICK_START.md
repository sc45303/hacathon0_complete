# SILVER TIER - QUICK START GUIDE

**Your AI Employee is ready to work!**

---

## 🚀 START HERE

### Step 1: Verify Installation

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts

# Run test suite
python test_silver_tier_complete.py
```

**Expected:** All 9 tests should pass ✅

---

### Step 2: Start the Automation

**Option A: Run All Components (Recommended)**

```bash
# Start Silver Tier Automation (continuous mode)
python silver_tier_automation.py --continuous
```

This runs:
- ✅ Gmail Watcher (every 2 min)
- ✅ Qwen Reasoning Loop (every 30 sec)
- ✅ Approval Processor (every 1 min)
- ✅ LinkedIn Scheduler (daily 9 AM)

**Press Ctrl+C to stop**

---

**Option B: Run Individual Components**

```bash
# Terminal 1: Qwen Reasoning Loop
python qwen_reasoning_loop.py --continuous

# Terminal 2: Approval Workflow
python approval_workflow.py --continuous

# Terminal 3: LinkedIn Automation
python linkedin_automation.py --continuous
```

---

### Step 3: Test the System

**Create a test task:**

```bash
# Create test file in Inbox
echo "This is a test task. Please process it." > Inbox/test_task.md
```

**Watch Qwen process it:**

```bash
# Qwen will:
# 1. Read the task from Inbox/
# 2. Create Plan.md in Plans/
# 3. Execute the plan
# 4. Move to Done/
```

**Check the results:**

```bash
# Look in these folders:
ls Plans/           # Should have Plan.md
ls Done/            # Should have processed task
ls Logs/            # Should have activity logs
```

---

## 📧 EMAIL AUTOMATION

### How It Works

1. **Gmail Watcher** detects new email
2. **Creates task** in `/Inbox/`
3. **Qwen processes** and creates plan
4. **If reply needed** → creates draft in `/Pending_Approval/`
5. **Human approves** → moves to `/Approved/`
6. **MCP sends** email
7. **Logged** in `/Done/email/`

### Test Email Flow

```bash
# 1. Manual email task
cat > Inbox/email_task.md << 'EOF'
---
type: email
from: test@example.com
subject: Test Email
---

Please reply to this test email.
EOF

# 2. Run Qwen loop
python qwen_reasoning_loop.py --run-once

# 3. Check Pending_Approval/ for draft
ls Pending_Approval/

# 4. Approve (move to Approved/)
move Pending_Approval/*.md Approved/

# 5. Run approval processor
python approval_workflow.py --run-once
```

---

## 💼 LINKEDIN AUTOMATION

### Daily Sales Posting

**Automatically generates and posts:**
- Educational content
- Thought leadership
- Product showcases
- Case studies
- Industry insights

### Manual Post (Test Now)

```bash
# 1. Create post file
cat > linkedin/manual_posts/my_post.txt << 'EOF'
Exciting news! 

We just launched our new AI Employee system.

It automates:
- Email processing
- Task management
- Social media posting
- Approval workflows

Want to learn more? DM me!

#AI #Automation #Productivity
EOF

# 2. Automation will detect and schedule it
# 3. Check scheduled/ folder
ls linkedin/scheduled/

# 4. Or post immediately
python linkedin_automation.py --post
```

### Generate AI Post

```bash
# Generate post with Qwen
python linkedin_automation.py --generate

# Check content folder
ls linkedin/content/
```

---

## ✅ APPROVAL WORKFLOW

### How It Works

```
Qwen creates draft
       ↓
Pending_Approval/
       ↓
Human reviews
       ↓
Move to Approved/  →  MCP executes  →  Done/
       ↓
Move to Rejected/  →  Archived
```

### Approve an Action

```bash
# 1. Check pending items
ls Pending_Approval/

# 2. Review the file
type Pending_Approval/APPROVAL_*.md

# 3. Approve (move to Approved/)
move Pending_Approval/APPROVAL_*.md Approved/

# 4. Processor will execute automatically
# Or run manually:
python approval_workflow.py --run-once
```

---

## 📊 MONITORING

### Check Status

```bash
# Dashboard
type Dashboard.md

# Recent logs
type Logs\*.jsonl

# Active plans
ls Plans/

# Scheduled tasks
python linkedin_automation.py --status
```

### View Activity Logs

```bash
# Today's logs
type Logs\2026-03-07.jsonl

# MCP logs
type Logs\mcp\*.jsonl

# LinkedIn logs
type Logs\linkedin\*.log
```

---

## 🛠️ TROUBLESHOOTING

### Qwen Not Processing Tasks

```bash
# Check if running
python qwen_reasoning_loop.py --run-once

# Check Inbox
ls Inbox/

# Check for errors in logs
type Logs\*.jsonl
```

### Approval Not Executing

```bash
# Check Approved folder
ls Approved/

# Run processor manually
python approval_workflow.py --run-once

# Check logs
type Logs\*.jsonl
```

### LinkedIn Not Posting

```bash
# Check credentials
type credentials\linkedin_credentials.json

# Test generation
python linkedin_automation.py --generate

# Check scheduled
ls linkedin\scheduled\
```

---

## 📋 COMMAND REFERENCE

### Silver Tier Automation

```bash
# Start all components
python silver_tier_automation.py --continuous

# Run single cycle
python silver_tier_automation.py --run-once

# Check status
python silver_tier_automation.py --status
```

### Qwen Reasoning Loop

```bash
# Continuous (processes Inbox every 30 sec)
python qwen_reasoning_loop.py --continuous

# Single cycle
python qwen_reasoning_loop.py --run-once

# With custom interval
python qwen_reasoning_loop.py --continuous --interval 60
```

### Approval Workflow

```bash
# Continuous (checks every 60 sec)
python approval_workflow.py --continuous

# Single cycle
python approval_workflow.py --run-once
```

### LinkedIn Automation

```bash
# Continuous
python linkedin_automation.py --continuous

# Generate post
python linkedin_automation.py --generate

# Post scheduled content
python linkedin_automation.py --post

# Check status
python linkedin_automation.py --status
```

### Testing

```bash
# Full Silver Tier test
python test_silver_tier_complete.py

# Test individual scripts
python -m py_compile qwen_skill_registry.py
python -m py_compile qwen_reasoning_loop.py
```

---

## 🎯 DAILY WORKFLOW

### Morning (9:00 AM)

1. **Check Dashboard.md**
   ```bash
   type Dashboard.md
   ```

2. **Review overnight activity**
   ```bash
   type Logs\*.jsonl
   ```

3. **Approve pending items**
   ```bash
   ls Pending_Approval/
   # Move to Approved/
   ```

### During Day

- **Drop files in Inbox/** for processing
- **Check Plans/** for active tasks
- **Monitor Logs/** for activity

### Evening

1. **Review completed tasks**
   ```bash
   ls Done/
   ```

2. **Check LinkedIn scheduled**
   ```bash
   ls linkedin\scheduled\
   ```

3. **Plan tomorrow's priorities**

---

## 🎓 NEXT STEPS

### Learn the System

1. **Read QWEN.md** - Full architecture
2. **Read Company_Handbook.md** - Rules & guidelines
3. **Read skills/SKILL.md** - All Agent Skills

### Customize

1. **Edit config.json** files for settings
2. **Add topics** to `linkedin/content/topics.json`
3. **Create templates** in `Templates/`

### Extend

1. **Add new skills** to `qwen_skill_registry.py`
2. **Create new watchers** for other services
3. **Integrate more MCP servers**

---

## 📞 SUPPORT

### Documentation

- `SILVER_TIER_COMPLETE.md` - Full report
- `LINKEDIN_AUTOMATION_COMPLETE.md` - LinkedIn guide
- `qwen.md` - Architecture overview

### Test Suite

```bash
# Verify everything works
python test_silver_tier_complete.py
```

---

## ✅ SUCCESS CHECKLIST

- [ ] Test suite passes (9/9)
- [ ] Dashboard.md updated
- [ ] Qwen processes Inbox tasks
- [ ] Approval workflow working
- [ ] LinkedIn automation ready
- [ ] Logs being created
- [ ] Folders organized

**You're ready to go! 🚀**

---

*Generated: 2026-03-07*  
*AI Employee Silver Tier*  
*Powered by Qwen*
