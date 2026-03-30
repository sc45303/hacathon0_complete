# 🚀 GOLD TIER - QUICK START GUIDE

**Get your Gold Tier AI Employee running in 5 minutes!**

---

## ⚡ PREREQUISITES

### **Already Installed (from Silver Tier):**
- ✅ Python 3.13+
- ✅ Node.js v24+
- ✅ Gmail API credentials
- ✅ LinkedIn API credentials
- ✅ Qwen Code subscription

### **New for Gold Tier:**
- ⏳ Twitter API credentials (optional for Twitter posting)
- ⏳ Facebook/Instagram credentials (optional for FB/IG monitoring)

---

## 📦 INSTALLATION

### **Step 1: Install New Dependencies**

```bash
# Navigate to scripts directory
cd AI_Employee_Vault/scripts

# Install Twitter API (for Twitter/X posting)
pip install tweepy

# Install Facebook SDK (for FB/IG monitoring)
pip install facebook-business

# Install requests (if not already installed)
pip install requests
```

### **Step 2: Set Up Credentials (Optional)**

**Twitter/X:**
```bash
# Create credentials file
cd ../../credentials
echo {} > twitter_config.json

# Edit with your Twitter API credentials
# Get from: https://developer.twitter.com/en/portal/dashboard
```

**Facebook/Instagram:**
```bash
# Create credentials file
echo {} > facebook_config.json

# Edit with your Facebook App credentials
# Get from: https://developers.facebook.com/apps
```

**Note:** Twitter and Facebook/Instagram credentials are **OPTIONAL**. The scripts will run without them and log warnings.

---

## 🧪 TEST GOLD TIER FEATURES

### **Test 1: CEO Briefing Generator** ⭐ **STANDOUT FEATURE**

```bash
# Navigate to scripts
cd AI_Employee_Vault/scripts

# Generate a test briefing
python ceo_briefing_generator.py --type weekly --days 7

# Expected output:
# ✅ Briefing generated: CEO_Briefing_*.md
# Location: AI_Employee_Vault/Briefings/CEO_Briefing_*.md
```

**What it does:**
- Analyzes last 7 days of logs
- Calculates revenue, tasks, social media metrics
- Identifies bottlenecks
- Generates recommendations
- Updates Dashboard.md

**Check result:**
```bash
# View generated briefing
cd ../Briefings
type CEO_Briefing_*.md
```

---

### **Test 2: Error Recovery**

```bash
# Test retry logic
python error_recovery.py --test-retry

# Expected output:
# ✓ Success after 3 attempts: Success!

# Test circuit breaker
python error_recovery.py --test-circuit-breaker

# Expected output:
# ✅ Circuit breaker opened after 3 failures

# Generate recovery report
python error_recovery.py --report
```

**What it does:**
- Tests exponential backoff retry
- Tests circuit breaker pattern
- Creates recovery status report

---

### **Test 3: Ralph Wiggum Persistence Loop**

```bash
# Run one iteration
python ralph_wiggum_loop.py --once

# Expected output:
# 🚀 Starting Ralph Wiggum Persistence Loop
# === RALPH LOOP ITERATION 1/10 ===
# ✅ Loop complete

# Run continuously (max 5 iterations)
python ralph_wiggum_loop.py --max-iterations 5 --delay 10
```

**What it does:**
- Processes all pending tasks
- Runs Qwen reasoning
- Executes approval workflow
- Detects task completion
- Generates completion report

---

### **Test 4: Twitter/X Poster** (Requires Credentials)

```bash
# Test connection
python twitter_poster.py --test-connection

# Test tweet generation
python twitter_poster.py --test-generate

# Create a test tweet (requires approval)
python twitter_poster.py --tweet "Testing Gold Tier AI Employee! #AI #Automation"

# Check Pending_Approval folder
cd ../Pending_Approval
dir TWITTER_*.md
```

**Without credentials:**
- Tweet will be created in Pending_Approval/
- Can't post to Twitter without API access
- Workflow still works!

---

### **Test 5: Facebook/Instagram Watcher** (Requires Credentials)

```bash
# Run once (check for new activity)
python facebook_instagram_watcher.py --once

# Expected output (without credentials):
# ⚠️ Not authenticated with Facebook

# With credentials:
# Found: X FB messages, Y FB comments, Z IG comments
```

**Without credentials:**
- Script runs but can't fetch data
- No errors - just logs warning
- Can still be tested with mock data

---

### **Test 6: Gold Tier Orchestrator**

```bash
# Check status (all components)
python gold_tier_orchestrator.py --status

# Start all components
python gold_tier_orchestrator.py --start

# Run for 1 hour (then auto-stop)
python gold_tier_orchestrator.py --duration 1

# Stop all components
python gold_tier_orchestrator.py --stop
```

**What it does:**
- Starts all 11 components
- Monitors health
- Auto-restarts failed components
- Generates CEO briefing on Mondays
- Processes error recovery queue hourly

---

## 🎯 FULL GOLD TIER DEMO

### **Run Complete System:**

```bash
# Navigate to scripts
cd AI_Employee_Vault/scripts

# Start Gold Tier Orchestrator (continuous mode)
python gold_tier_orchestrator.py --start

# Let it run for 5-10 minutes
# Watch logs in real-time:
# AI_Employee_Vault/Logs/gold_tier_orchestrator.log
```

### **Observe:**

1. **Gmail Watcher** - Checks every 2 minutes
2. **LinkedIn Scheduler** - Checks every 1 minute
3. **Qwen Reasoning** - Runs every 30 seconds
4. **Approval Workflow** - Processes every 1 minute
5. **Plan Executor** - Runs every 30 seconds
6. **Error Recovery** - Processes queue hourly
7. **CEO Briefing** - Generates on Mondays

### **Check Results:**

```bash
# View latest logs
cd ../Logs
type gold_tier_orchestrator.log

# View generated briefings
cd ../Briefings
dir *.md

# View audit logs
cd ../Logs
dir *.json
```

---

## ✅ VERIFICATION CHECKLIST

After running tests, verify:

- [ ] **CEO Briefing generated**
  - Check: `Briefings/CEO_Briefing_*.md`
  - Should have revenue, tasks, social metrics

- [ ] **Error Recovery tested**
  - Check: `Logs/recovery_report_*.md`
  - Should show circuit breaker states

- [ ] **Ralph Loop tested**
  - Check: `Briefings/Ralph_Loop_Report_*.md`
  - Should show completion status

- [ ] **All components running**
  - Run: `python gold_tier_orchestrator.py --status`
  - Should show 🟢 for all enabled components

- [ ] **Audit logs created**
  - Check: `Logs/YYYY-MM-DD.json`
  - Should have JSON entries

---

## 🐛 TROUBLESHOOTING

### **"Module not found" Errors:**

```bash
# Install missing module
pip install <module-name>

# Or install all at once
pip install tweepy facebook-business requests
```

### **"Credentials not found" Warnings:**

These are **NORMAL** if you haven't set up Twitter/Facebook credentials.

**To suppress warnings:**
```bash
# Create empty credential files
cd credentials
echo {} > twitter_config.json
echo {} > facebook_config.json
```

### **"Port already in use" Errors:**

```bash
# Stop all components
python gold_tier_orchestrator.py --stop

# Wait 10 seconds
# Start again
python gold_tier_orchestrator.py --start
```

### **Components Not Starting:**

```bash
# Check individual component
python gmail_watcher_enhanced.py --once

# Check logs
cd Logs
type gmail_watcher_enhanced.log
```

---

## 📊 EXPECTED OUTPUT

### **Orchestrator Status:**

```
Gold Tier AI Employee Status
============================================================
Running: True
Timestamp: 2026-03-11T10:30:00

Components:
  🟢 gmail_watcher: Running (interval: 120s)
  🟢 linkedin_scheduler: Running (interval: 60s)
  🟢 twitter_poster: Running (interval: 7200s)
  🟢 facebook_instagram_watcher: Running (interval: 300s)
  🟢 qwen_reasoning: Running (interval: 30s)
  🟢 approval_workflow: Running (interval: 60s)
  🟢 plan_executor: Running (interval: 30s)
  🟢 ceo_briefing: Stopped (scheduled for Monday)
  🟢 error_recovery: Running (interval: 3600s)
============================================================
```

### **CEO Briefing Preview:**

```markdown
# Monday Morning CEO Briefing

**Period:** March 04 - March 11, 2026  
**Status:** 🟢 On Track

## Executive Summary
This week showed excellent revenue performance...

## Revenue
| Metric | Value | Target |
|--------|-------|--------|
| Total Revenue | $4,500 | $5,000 |
| Target Progress | 90% | 100% |
```

---

## 🎉 SUCCESS!

If you see:
- ✅ CEO Briefing generated
- ✅ All components 🟢 in status
- ✅ Audit logs being created
- ✅ No critical errors in logs

**Your Gold Tier AI Employee is working!** 🚀

---

## 📚 NEXT STEPS

1. **Read Full Documentation:**
   - `GOLD_TIER_COMPLETE.md` - Complete verification
   - `README.md` - Setup and usage
   - `SECURITY.md` - Security practices

2. **Customize:**
   - Edit `Business_Goals.md` with your targets
   - Edit `Company_Handbook.md` with your rules
   - Set up Twitter/Facebook credentials (optional)

3. **Run in Background:**
   ```bash
   # Windows Task Scheduler
   # Or use: start /B python gold_tier_orchestrator.py --start
   ```

4. **Prepare for Hackathon:**
   - Record demo video (optional)
   - Submit GitHub URL when submission opens

---

**Gold Tier Complete!** 🏆  
*Your life and business on autopilot*
