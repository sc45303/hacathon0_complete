# ✅ Quick Test - Email Automation (CORRECT WAY)

**Problem Fixed:** Orchestrator now prioritizes EMAIL_* files over other files

**What Changed:**
- ✅ Orchestrator scans email/ folder FIRST
- ✅ Then whatsapp/ folder
- ✅ Then main Needs_Action/ folder
- ✅ Old test files won't interfere anymore

---

## 🚀 Complete Test (5 Minutes)

### Step 0: Clean Up Old Files (IMPORTANT!)

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault

# Delete old test files that interfere
del Needs_Action\test_correct_inbox.txt
del Needs_Action\test_final.txt

# Clean up old approvals
del Pending_Approval\*.md 2>nul
del Approved\*.md 2>nul
```

---

### Step 1: Send Test Email

From another email (or same account), send to: **sc3078745@gmail.com**

**Subject:** `Test Email Automation - Please Reply`

**Body:**
```
This is a test email.

Please reply to confirm you received this message.

Thanks
```

**⚠️ DON'T open/read the email in Gmail after sending!**

---

### Step 2: Run Gmail Watcher

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python gmail_watcher.py --once
```

**Expected Output:**
```
Found 1 new emails
Created action file: EMAIL_*.md
```

**Verify:**
```bash
cd ..
dir Needs_Action\email\
```
Should see: `EMAIL_*.md`

---

### Step 3: Edit Email File (VERY IMPORTANT!)

```bash
notepad Needs_Action\email\EMAIL_*.md
```

**DELETE everything in the Notes section and replace with this EXACT text:**

```markdown
## Notes

**User Notes Section:**

**ACTION REQUIRED: Send email reply**

I need you to send a reply to this email.

**Reply Details:**
- **To:** [sender email]
- **Subject:** Re: Test Email Automation - Please Reply
- **Body:** 
  Dear Sender,
  
  Thank you for your email. I confirm receipt of this test message.
  
  Best regards,
  Suhail Khan

**INSTRUCTION:** Create approval request for this email reply.
```

**Save (Ctrl+S) and Close (Alt+F4)**

---

### Step 4: Run Auto Executor

```bash
cd scripts
python auto_executor.py --once
```

**Expected Output:**
```
Found 1 files to process
Running orchestrator... ✓
Running plan generator... ✓
Using Qwen Code at: [path]
Task completed successfully
Running approval creator...        ← NEW!
Approval creator completed successfully   ← NEW!
Moved EMAIL_*.md to Done/
Dashboard updated
```

---

### Step 5: Check Approval File Created! ✅

```bash
cd ..
dir Pending_Approval\
```

**Expected:**
```
APPROVAL_email_reply_20260303_*.md
```

**Read it:**
```bash
type Pending_Approval\APPROVAL_*.md
```

**Expected Content:**
```markdown
---
type: approval_request
action: email_send
created: 2026-03-03T18:30:00
---

# Approval Request: Send Email Reply

## Reply Draft
Dear Sender,

Thank you for your email. I confirm receipt of this test message.

Best regards,
Suhail Khan

## To Approve
Move this file to /Approved folder
```

---

### Step 6: Approve the Email

```bash
move Pending_Approval\APPROVAL_*.md Approved\
```

---

### Step 7: Send Email

```bash
cd scripts
python approval_processor.py --once
```

**Expected Output:**
```
Starting Approval Processor
Found 1 approved files to process
Executing action: email_send
Sending email to [sender] with subject: Re: Test Email Automation
Email sent successfully. Message ID: abc123
```

---

### Step 8: Verify Email Sent! ✅

1. Open Gmail in browser
2. Go to **"Sent"** folder
3. Find your reply email!

**Subject should be:** `Re: Test Email Automation - Please Reply`

---

## 🔧 If Approval File Still Not Created

### Check These:

**1. Did you edit the file CORRECTLY?**

Open the email file and verify it has:
```markdown
**ACTION REQUIRED: Send email reply**

**INSTRUCTION:** Create approval request for this email reply.
```

**2. Did you DELETE the template text?**

❌ WRONG (template text still there):
```
**User Notes Section:**
_Add your notes and instructions here.
Send a reply
```

✅ RIGHT (template deleted, clear instructions):
```
**User Notes Section:**

**ACTION REQUIRED: Send email reply**

Please send this reply...
```

**3. Check logs:**

```bash
type scripts\logs\auto_executor.log
type scripts\logs\approval_creator.log
```

**4. Run approval creator manually:**

```bash
cd scripts
python approval_creator.py --once
```

---

## 📋 Checklist

Use this checklist to verify each step:

- [ ] Old test files deleted from Needs_Action/
- [ ] Test email sent (kept UNREAD)
- [ ] Gmail Watcher created EMAIL_*.md
- [ ] Email file edited with CLEAR instructions
- [ ] Template text DELETED from Notes section
- [ ] Auto Executor ran successfully
- [ ] Approval creator ran (check logs)
- [ ] APPROVAL_*.md file in Pending_Approval/
- [ ] Approval file moved to Approved/
- [ ] Email sent via approval_processor.py
- [ ] Email appears in Gmail Sent folder

---

## 🎯 Common Mistakes

### ❌ Mistake 1: Not Deleting Template Text

**Wrong:**
```markdown
**User Notes Section:**
_Add your notes and instructions here.
Send a reply
```

**Right:**
```markdown
**User Notes Section:**

**ACTION REQUIRED: Send email reply**

[Your actual reply text]
```

---

### ❌ Mistake 2: Vague Instructions

**Wrong:**
```
reply to this
```

**Right:**
```
**ACTION REQUIRED: Send email reply**

Please send the following reply:
---
[Exact reply text here]
---

Create approval request for this email.
```

---

### ❌ Mistake 3: Old Files Interfering

**Problem:** Old test files in Needs_Action/ get processed instead of email

**Solution:** Delete old files OR orchestrator now prioritizes email/ folder (FIXED!)

---

### ❌ Mistake 4: Not Running Approval Creator

**Problem:** Auto Executor didn't create approval file

**Solution:** Updated auto_executor.py to run approval_creator.py automatically (FIXED!)

---

## 🚨 Still Not Working?

### Run Diagnostics:

```bash
# 1. Check email file exists
dir Needs_Action\email\EMAIL_*.md

# 2. Check current_task.md
type current_task.md
# Should mention EMAIL_*, not FILE_*

# 3. Check plans folder
dir Plans\

# 4. Run approval creator manually
cd scripts
python approval_creator.py --once

# 5. Check approval creator logs
type logs\approval_creator.log

# 6. Check if approval created
cd ..
dir Pending_Approval\
```

---

**Last Updated:** 2026-03-03  
**Status:** ✅ Fixed and Ready  
**Orchestrator:** Prioritizes email/ folder  
**Auto Executor:** Runs approval creator  
**Next:** Follow steps above EXACTLY
