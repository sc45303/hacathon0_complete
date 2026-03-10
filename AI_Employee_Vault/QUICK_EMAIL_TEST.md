# Quick Email Automation Test (15 Minutes)

**Purpose:** Fast test to verify email automation is working

---

## ⚡ Quick Test Steps

### Step 1: Check Prerequisites (2 min)

```bash
# 1. Verify credentials exist
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault
dir credentials\

# You should see: gmail_credentials.json
# If not, see setup section below.

# 2. Verify scripts exist
dir scripts\gmail_watcher.py
dir scripts\auto_executor.py
dir scripts\approval_processor.py
```

---

### Step 2: Test Gmail Connection (3 min)

```bash
cd AI_Employee_Vault\scripts

# Run diagnostic
python gmail_watcher.py --diagnostic
```

**Expected Output:**
```
Running Gmail Watcher diagnostic...
Connected to Gmail as: your-email@gmail.com
Found X new emails
```

**First Time?** It will show a URL:
1. Open URL in browser
2. Login with Gmail
3. Grant permissions
4. Copy authorization code
5. Paste in terminal

---

### Step 3: Run Gmail Watcher (2 min)

```bash
# Process emails once
python gmail_watcher.py --once --interval 30
```

**Expected:**
```
Found X new emails
Created action file: EMAIL_xxx.md
```

**Verify:**
```bash
cd ..
dir Needs_Action\email\
```

You should see `EMAIL_*.md` files.

---

### Step 4: Run Auto Executor (5 min)

```bash
cd scripts
python auto_executor.py --once
```

**Expected:**
```
Found X files to process
Running orchestrator...
Running plan generator...
Using Qwen Code at: [path]
Starting Ralph Wiggum loop...
Task completed successfully
Moved files to Done/
Dashboard updated
```

**Verify:**
```bash
cd ..
dir Needs_Action\email\      # Should be empty
dir Done\email\              # Should have files
type Dashboard.md            # Should show recent activity
```

---

### Step 5: Test Reply Workflow (3 min)

**Create test email:**

```bash
# Create test email file
notepad Needs_Action\email\EMAIL_test_manual.md
```

Paste this content:
```markdown
---
type: email
from: test@example.com
to: You
subject: Test Reply
received: 2026-03-03T12:00:00
priority: normal
status: pending
gmail_id: test_manual
---

## Email Content

Please reply to this test email.

Thanks!

## Notes

Test email for automation testing.
```

**Run Auto Executor:**
```bash
cd scripts
python auto_executor.py --once
```

**Check for approval request:**
```bash
cd ..
dir Pending_Approval\
```

You should see an `APPROVAL_email_send_*.md` file.

---

## ✅ Quick Verification

```bash
# All should be empty:
dir Needs_Action\email\
dir Pending_Approval\

# All should have files:
dir Done\email\
dir Done\approvals\

# Check logs exist:
dir Logs\
type Logs\2026-03-03.json
```

---

## 🚨 Quick Troubleshooting

### "Gmail credentials not found"
```bash
# You need to create credentials first
# See: EMAIL_AUTOMATION_TEST_GUIDE.md - PHASE 1
```

### "Qwen Code not found"
```bash
# Install Qwen Code
npm install -g @anthropic-ai/qwen-code

# Or verify installation
where qwen
```

### "No files to process"
```bash
# Make sure files exist in Needs_Action/email/
dir Needs_Action\email\

# If empty, run Gmail Watcher first
cd scripts
python gmail_watcher.py --once
```

---

## 📊 Test Results

Fill this out after testing:

| Test | Status | Notes |
|------|--------|-------|
| Gmail Authentication | ✅/❌ | |
| Gmail Watcher | ✅/❌ | |
| Auto Executor | ✅/❌ | |
| Qwen Code Execution | ✅/❌ | |
| File Movement | ✅/❌ | |
| Dashboard Update | ✅/❌ | |

**Overall:** PASS / FAIL

**Issues Found:**
- 
- 

**Next Steps:**
- 

---

**Quick Test Version:** 1.0
**Time Required:** 15 minutes
**Tier:** Silver
