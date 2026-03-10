# 🔧 Troubleshooting: Email Not Detected

**Problem:** Automation is running but emails are not being detected

---

## ✅ Quick Fix (Do These Steps)

### Step 1: Clear Cache

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault
del cache\processed_emails.json
```

**Why:** Cache thinks email was already processed

---

### Step 2: Make Email UNREAD

1. Open Gmail in browser
2. Find your test email
3. If NOT bold → Click the dot/icon next to it
4. Or press **Shift + U** to mark as unread
5. Email should show as **bold** (unread)

---

### Step 3: Test Gmail Watcher Manually

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python gmail_watcher.py --once
```

**Expected Output:**
```
Found 1 new emails
Created action file: EMAIL_*.md
```

**If still shows "0 new emails":**
- Email is still marked as READ
- OR email is in cache
- Repeat Steps 1 & 2

---

### Step 4: Restart Automation

**Stop current automation:**
- Press **Ctrl+C** in terminal

**Clear cache again:**
```bash
cd ..
del cache\processed_emails.json
```

**Restart automation:**
```bash
cd scripts
python automation_runner.py
```

---

## 🔍 Why This Happens

### Reason 1: Email Already Read

Gmail Watcher ONLY checks **UNREAD** emails.

**Check:**
```bash
python gmail_watcher.py --diagnostic
```

If shows "Found 0 new emails" → Email is READ

**Fix:** Mark as unread in Gmail

---

### Reason 2: Email in Cache

Gmail Watcher caches processed email IDs to avoid duplicates.

**Check:**
```bash
type ..\cache\processed_emails.json
```

If your email ID is in there → It won't be processed again

**Fix:** Delete cache file

---

### Reason 3: Email in Wrong Folder

Email might be in Promotions/Social/Spam instead of Primary

**Check:**
- Open Gmail
- Look in Primary inbox
- If in Promotions/Social → Move to Primary

**Fix:** Move email to Primary inbox

---

## 📊 Complete Diagnostic

Run this to check everything:

```bash
# 1. Check Gmail connection
cd scripts
python gmail_watcher.py --diagnostic

# 2. Check cache
cd ..
type cache\processed_emails.json

# 3. Check if email file exists
dir Needs_Action\email\

# 4. Check logs
type scripts\logs\gmail_watcher.log
```

---

## 🎯 Expected Flow

```
1. Send email (keep UNREAD)
   ↓
2. Clear cache
   ↓
3. Gmail Watcher runs (every 2 min)
   ↓
4. Logs show: "Found 1 new emails"
   ↓
5. File created: Needs_Action/email/EMAIL_*.md
   ↓
6. Auto Executor runs (every 5 min)
   ↓
7. Creates PLAN_*.md and APPROVAL_*.md
   ↓
8. Approval file in Pending_Approval/
   ↓
9. You approve (move to Approved/)
   ↓
10. Email sent automatically!
```

---

## 🚨 Still Not Working?

### Send FRESH Test Email

1. **Stop automation** (Ctrl+C)
2. **Clear cache** (`del cache\processed_emails.json`)
3. **Send NEW email** to sc3078745@gmail.com
   - Subject: `Test After Cache Clear`
   - Body: `Testing automation`
   - **DON'T open it in Gmail!**
4. **Start automation** (`python automation_runner.py`)
5. **Wait 2 minutes**
6. **Check logs** and `Needs_Action/email/` folder

---

**Last Updated:** 2026-03-03  
**Status:** Debugging Email Detection  
**Next:** Clear cache + Mark as unread + Test
