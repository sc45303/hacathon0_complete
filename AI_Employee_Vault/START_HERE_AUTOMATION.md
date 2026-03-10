# 🚀 START HERE - Complete Automation Setup

**AI Employee - Silver Tier**  
**Status:** ✅ Ready for Full Automation

---

## 🎯 What You Get (Fully Automated!)

Once setup is complete:

```
✅ Gmail Watcher - Checks Gmail every 2 minutes automatically
✅ Email Processing - Creates files with suggestions automatically  
✅ Plan Creation - AI creates plans for emails automatically
✅ Approval Creation - Creates approval requests automatically
✅ Email Sending - Sends approved emails automatically
✅ Logging - Creates complete audit logs automatically
✅ Dashboard Updates - Updates dashboard automatically
```

**NO manual commands needed after setup!**

---

## 📋 Setup Steps (Do These Once)

### Step 1: Re-authenticate Gmail for SEND Permissions

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python gmail_authenticate.py
```

**GRANT ALL PERMISSIONS** including "Send emails"

**Expected:**
```
✅ SUCCESS! Authentication complete!
Your Gmail account now has FULL access including:
  ✅ Read emails
  ✅ Send emails  ← This is what we need!
```

---

### Step 2: Clean Up Old Files

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault

# Delete old test files
del Needs_Action\test_correct_inbox.txt
del Needs_Action\test_final.txt

# Clean old approvals
del Pending_Approval\*.md 2>nul
del Approved\*.md 2>nul
```

---

### Step 3: Install Automation (Choose One)

#### **Option A: Run at Windows Startup** (Recommended - Simple!)

```bash
cd scripts
python install_automation.py
```

**When prompted, choose:** `1` (Run at Windows Startup)

**What happens:**
- Creates shortcut in Windows Startup folder
- Automation starts automatically when you log in
- Runs in background continuously

---

#### **Option B: Manual Start** (Test First)

```bash
cd scripts
python automation_runner.py
```

**What happens:**
- Automation starts immediately
- Runs in foreground (you see the logs)
- Press Ctrl+C to stop

**Test this first to make sure everything works!**

---

### Step 4: Test Complete Automation

#### 4.1: Make Sure Automation is Running

Either:
- **If Option A:** Restart your computer (automation starts automatically)
- **If Option B:** Run `python automation_runner.py` and keep terminal open

You should see:
```
============================================================
AI Employee - Complete Automation Starting
============================================================
Components:
  - Gmail Watcher: Every 120s
  - Auto Executor: Every 300s
  - Approval Processor: Every 60s
============================================================
All components running! Press Ctrl+C to stop
============================================================
```

#### 4.2: Send Test Email

From another email (or same account), send to: **sc3078745@gmail.com**

**Subject:** `Test Full Automation`

**Body:**
```
This is a test of the full automation system.

Please reply to confirm automation is working.

Thanks
```

**⚠️ DON'T open the email in Gmail!**

#### 4.3: Wait 2-3 Minutes

The automation will:
1. ✅ Detect email (Gmail Watcher - 2 min)
2. ✅ Create EMAIL_*.md file
3. ✅ Process email (Auto Executor - 5 min)
4. ✅ Create PLAN_*.md
5. ✅ Create APPROVAL_*.md in Pending_Approval/

#### 4.4: Check Approval Created

```bash
# Open new terminal
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault
dir Pending_Approval\
```

**You should see:** `APPROVAL_email_reply_*.md`

**Read it:**
```bash
type Pending_Approval\APPROVAL_*.md
```

#### 4.5: Approve the Email (THIS IS THE ONLY MANUAL STEP!)

```bash
move Pending_Approval\APPROVAL_*.md Approved\
```

#### 4.6: Wait 1 Minute

Approval Processor runs every 1 minute and will:
- Detect approved file
- Send email via Gmail API
- Move file to Done/approvals/
- Create log entry

#### 4.7: Verify Email Sent!

1. Open Gmail in browser
2. Go to **"Sent"** folder
3. Find your reply email!

**Subject:** `Re: Test Full Automation`

---

## 🔄 How It Works (Automatic Flow)

```
┌─────────────────────────────────────────────────────────┐
│             FULLY AUTOMATED WORKFLOW                     │
└─────────────────────────────────────────────────────────┘

1. Email arrives in Gmail
   ↓ (Automatic - Gmail Watcher every 2 min)
2. EMAIL_*.md created in Needs_Action/email/
   ↓ (Automatic - Auto Executor every 5 min)
3. Qwen Code processes email
   ↓
4. PLAN_*.md created (for complex tasks)
   ↓
5. APPROVAL_*.md created in Pending_Approval/
   ↓ (WAITING FOR YOU - Only Manual Step!)
6. YOU move approval to Approved/
   ↓ (Automatic - Approval Processor every 1 min)
7. Email sent via Gmail API
   ↓
8. File moved to Done/
   ↓
9. Logs created, Dashboard updated
   ↓
[Repeat for next email]
```

---

## 📁 What Runs in Background

| Component | Runs Every | What It Does |
|-----------|------------|--------------|
| **Gmail Watcher** | 2 minutes | Checks Gmail for new emails |
| **Auto Executor** | 5 minutes | Processes emails, creates plans & approvals |
| **Approval Processor** | 1 minute | Sends approved emails |
| **Automation Runner** | Continuous | Runs all 3 components |

---

## 🎯 Only ONE Manual Step!

The **ONLY** thing you need to do manually:

**When approval file is created:**
```
1. You get notification (check Pending_Approval/ folder)
2. Review the draft reply
3. Move file to Approved/ folder
4. Email sends automatically!
```

**Everything else is 100% automatic!**

---

## 🔧 Troubleshooting

### Automation Not Starting?

**Check if Python is running:**
```bash
tasklist | findstr python
```

**Should see:** `python.exe` running

**If not running:**
```bash
cd scripts
python automation_runner.py
```

---

### Emails Not Being Detected?

**Check Gmail Watcher logs:**
```bash
type scripts\logs\gmail_watcher.log
```

**Should see:** "Found X new emails"

**If not:**
1. Make sure email is UNREAD
2. Check credentials: `dir credentials\gmail_token.json`
3. Re-authenticate: `python gmail_authenticate.py`

---

### Approvals Not Being Created?

**Check Auto Executor logs:**
```bash
type scripts\logs\auto_executor.log
```

**Should see:**
- "Running approval creator..."
- "Approval creator completed successfully"

**If not:**
1. Make sure email file has clear instructions
2. Check current_task.md mentions EMAIL_*
3. Run approval creator manually: `python approval_creator.py --once`

---

### Emails Not Sending?

**Check Approval Processor logs:**
```bash
type scripts\logs\approval_processor.log
```

**Should see:** "Email sent successfully"

**If error "invalid_scope":**
- Re-authenticate: `python gmail_authenticate.py`
- GRANT ALL PERMISSIONS

---

## 📊 Quick Commands Reference

### Start Automation
```bash
cd scripts
python automation_runner.py
```

### Install at Startup
```bash
python install_automation.py
# Choose option 1
```

### Uninstall
```bash
python install_automation.py --uninstall
```

### Test All Components Once
```bash
python automation_runner.py --once
```

### Check Logs
```bash
type logs\automation_runner.log
type logs\gmail_watcher.log
type logs\auto_executor.log
type logs\approval_processor.log
```

### Stop Automation
- Press **Ctrl+C** in terminal

---

## ✅ Setup Checklist

- [ ] Step 1: Re-authenticate Gmail (`python gmail_authenticate.py`)
- [ ] Step 2: Clean up old files (delete test files)
- [ ] Step 3: Install automation (choose Option A or B)
- [ ] Step 4: Test with email (send test email)
- [ ] Step 5: Verify approval created
- [ ] Step 6: Approve and verify email sent
- [ ] Step 7: Check logs (all components running)

---

## 🎉 After Setup

**Once everything is working:**

1. **Forget about it!** Automation runs in background
2. **Just check Pending_Approval/** folder occasionally
3. **Approve emails** when you see approval files
4. **Everything else is automatic!**

---

## 📞 Support Files

- **Complete Workflow:** `EMAIL_AUTOMATION_WORKFLOW.md`
- **Quick Test:** `QUICK_TEST_EMAIL.md`
- **Troubleshooting:** `TROUBLESHOOTING_APPROVAL.md`
- **Re-authenticate:** `REAUTHENTICATE_GMAIL.md`
- **Implementation:** `EMAIL_AUTOMATION_COMPLETE.md`

---

**Last Updated:** 2026-03-03  
**Status:** ✅ Ready for Full Automation  
**Next:** Follow Step 1-4 above!
