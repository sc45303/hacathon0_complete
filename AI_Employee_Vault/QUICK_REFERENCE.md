# 🚀 AI Employee - Quick Reference Card

**Status:** ✅ **FULLY AUTOMATED & WORKING**

---

## 📊 Complete Flow (Visual)

```
┌─────────────────────────────────────────────────────────────────┐
│             EMAIL AUTOMATION - COMPLETE FLOW                     │
└─────────────────────────────────────────────────────────────────┘

1. 📧 EMAIL ARRIVES
   sc3078745@gmail.com
   ↓ (Wait: 2 min)
   
2. 🔍 GMAIL WATCHER DETECTS
   - Checks Gmail API
   - Finds UNREAD emails
   - Creates EMAIL_*.md
   ↓ (Wait: 5 min)
   
3. 🤖 AUTO EXECUTOR PROCESSES
   - Qwen Code reads email
   - Reads YOUR notes
   - Drafts reply
   - Creates approval
   ↓ (Wait: YOU)
   
4. ✅ YOU APPROVE (ONLY MANUAL STEP!)
   move Pending_Approval\APPROVAL_*.md Approved\
   ↓ (Wait: 1 min)
   
5. 🚀 APPROVAL PROCESSOR SENDS
   - Sends via Gmail API
   - Email in Sent folder
   - Logs created
   ↓
   
6. 🎉 COMPLETE!
   Dashboard updated
   Audit trail saved
```

---

## ⏱️ Automation Schedule

| Component | Runs Every | Automatic? |
|-----------|------------|------------|
| Gmail Watcher | 2 minutes | ✅ YES |
| Auto Executor | 5 minutes | ✅ YES |
| Approval Processor | 1 minute | ✅ YES |
| Email Sending | After approval | ✅ YES |

**Everything is AUTOMATIC except Step 4 (your approval)!**

---

## 📁 Folder Workflow

```
Gmail Inbox
   ↓ (Gmail Watcher - 2 min)
Needs_Action/email/EMAIL_*.md
   ↓ (Auto Executor - 5 min)
Pending_Approval/APPROVAL_*.md
   ↓ (YOU - Manual)
Approved/
   ↓ (Approval Processor - 1 min)
Done/approvals/
   ↓
Gmail Sent Folder ✅
```

---

## 🎯 What You Do vs What's Automatic

### ✅ **AUTOMATIC (No Action Needed):**

- [x] Checking Gmail for new emails
- [x] Creating EMAIL_*.md files
- [x] Processing emails with AI
- [x] Creating draft replies
- [x] Creating approval requests
- [x] Sending approved emails
- [x] Creating audit logs
- [x] Updating dashboard

### ⚠️ **MANUAL (You Do This):**

- [ ] **Approve emails** (move file to Approved/)

**That's the ONLY manual step!**

---

## 🔧 Quick Commands

### **Start Automation:**
```bash
cd scripts
python automation_runner.py
# Keep terminal open - runs continuously!
```

### **Check Status:**
```bash
# Check unread emails
python gmail_watcher.py --diagnostic

# Check pending files
dir Needs_Action\email\

# Check approvals waiting
dir Pending_Approval\

# Check logs
type logs\automation_runner.log
```

### **Stop Automation:**
```
Press Ctrl+C in terminal
```

---

## 📊 File Types Explained

| File Type | Location | Purpose |
|-----------|----------|---------|
| **EMAIL_*.md** | Needs_Action/email/ | New emails from Gmail |
| **PLAN_*.md** | Plans/ | AI execution plans |
| **APPROVAL_*.md** | Pending_Approval/ | Waiting for your approval |
| **LOG_*.json** | Logs/ | Audit trail |

---

## ✅ Testing Checklist

**To verify automation is working:**

- [ ] Automation runner is running (`python automation_runner.py`)
- [ ] Logs show "Running Gmail Watcher..." every 2 min
- [ ] Logs show "Running Auto Executor..." every 5 min
- [ ] Logs show "Running Approval Processor..." every 1 min
- [ ] Email files created in Needs_Action/email/
- [ ] Approval files created in Pending_Approval/
- [ ] Approved emails sent (check Gmail Sent folder)

---

## 🎯 Common Scenarios

### **Scenario 1: New Email Arrives**

```
What happens:
1. Gmail Watcher detects (2 min)
2. EMAIL_*.md created
3. Auto Executor processes (5 min)
4. If reply needed → APPROVAL_*.md created
5. You approve
6. Email sent (1 min)
```

### **Scenario 2: You Approve Email**

```
What you do:
move Pending_Approval\APPROVAL_*.md Approved\

What happens:
1. Approval Processor detects (1 min)
2. Reads approval file
3. Sends email via Gmail API
4. Moves to Done/approvals/
5. Creates log entry
6. Updates dashboard
```

### **Scenario 3: Check If Working**

```bash
# Check logs
type logs\gmail_watcher.log
type logs\auto_executor.log
type logs\approval_processor.log

# Should see recent activity with timestamps
```

---

## 🚨 Troubleshooting

### **Emails Not Detected?**

```bash
# Clear cache
del cache\processed_emails.json

# Make sure email is UNREAD
# Check in Gmail - should be BOLD

# Test manually
python gmail_watcher.py --once
```

### **Approvals Not Created?**

```bash
# Check email file has instructions
notepad Needs_Action\email\EMAIL_*.md

# Add in Notes section:
**ACTION REQUIRED: Send email reply**
```

### **Emails Not Sent?**

```bash
# Check approval file in Approved/
dir Approved\

# Run approval processor manually
python approval_processor.py --once

# Check Gmail authentication
python gmail_authenticate.py
```

---

## 📞 Support Files

- **Complete Guide:** `COMPLETE_WORKING_GUIDE.md`
- **Email Workflow:** `EMAIL_AUTOMATION_WORKFLOW.md`
- **Troubleshooting:** `TROUBLESHOOT_EMAIL_DETECTION.md`
- **Quick Test:** `QUICK_TEST_EMAIL.md`
- **Setup Guide:** `START_HERE_AUTOMATION.md`

---

## 🎉 Success Indicators

**Automation is working when you see:**

✅ Logs show components running every 2/5/1 minutes  
✅ EMAIL_*.md files appear in Needs_Action/email/  
✅ APPROVAL_*.md files appear in Pending_Approval/  
✅ Approved emails appear in Gmail Sent folder  
✅ Dashboard.md updated with recent activity  
✅ Logs/2026-03-04.json has entries  

---

**Last Updated:** 2026-03-04  
**Status:** ✅ Fully Automated  
**Email Sent Test:** ✅ WORKING  
**Next:** Keep automation running!
