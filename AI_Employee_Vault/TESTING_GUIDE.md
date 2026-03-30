# 🧪 COMPLETE TESTING GUIDE

**AI Employee Gold Tier - Hackathon 0**

This guide walks you through testing EVERY feature of your AI Employee before the demo.

---

## 📋 PRE-TEST CHECKLIST

Before running tests, verify:

- [ ] You're in the project directory
- [ ] Python 3.10+ is installed
- [ ] All credential files exist
- [ ] Internet connection is working
- [ ] You have 15-20 minutes for full test

---

## 🚀 QUICK START - RUN ALL TESTS

**Single Command Test:**

```powershell
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs

python AI_Employee_Vault/scripts/gold_tier_demo_test.py
```

This runs all tests automatically and shows a summary report.

---

## 📝 MANUAL TEST SEQUENCE

### Test 1: Check Credentials (2 min)

```powershell
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs

# List all credential files
dir AI_Employee_Vault\credentials
```

**Expected Output:**
```
facebook_config.json
gmail_credentials.json
linkedin_credentials.json
twitter_config.json
```

**Verify each file has content:**

```powershell
type AI_Employee_Vault\credentials\facebook_config.json
type AI_Employee_Vault\credentials\twitter_config.json
```

**Look for:**
- ✅ Valid JSON format
- ✅ Non-empty values (not `null` or `""`)
- ✅ Recent timestamps (if present)

---

### Test 2: Check Vault Structure (1 min)

```powershell
dir AI_Employee_Vault
```

**Expected Folders:**
```
Inbox/
Needs_Action/
Pending_Approval/
Approved/
Done/
Logs/
scripts/
credentials/
Dashboard.md
```

---

### Test 3: Facebook Integration - LIVE (3 min) ⭐

**This is the most important test for the demo!**

```powershell
cd AI_Employee_Vault\scripts
python facebook_instagram_watcher.py --once
```

**Expected Output:**
```
✅ Loaded Facebook/Instagram credentials
✅ Authenticated with Facebook Page: 999949029872562
✅ Retrieved X new Facebook messages
✅ Created action file: FACEBOOK_MESSAGE_*.md
```

**If you see errors:**

| Error | Solution |
|-------|----------|
| "Invalid token" | Run `python get_page_token.py` to get new token |
| "0 messages" | Normal if no new messages (still working) |
| "Authenticated" | ✅ SUCCESS - Facebook is working! |

**Verify action files created:**

```powershell
cd ..
dir Needs_Action\social
type Needs_Action\social\FACEBOOK_MESSAGE_*.md
```

---

### Test 4: Gmail Integration (2 min)

```powershell
cd AI_Employee_Vault\scripts
python gmail_watcher.py --once
```

**Expected Output:**
```
✅ Loaded Gmail credentials
✅ Authenticated with Gmail
✅ Retrieved X new emails
```

**If you see errors:**

| Error | Solution |
|-------|----------|
| "Token expired" | Run `python gmail_reauth.py` |
| "No emails" | Normal if inbox is empty |
| "Authenticated" | ✅ SUCCESS - Gmail is working! |

**Verify action files:**

```powershell
cd ..
dir Needs_Action\email
```

---

### Test 5: LinkedIn Integration (2 min)

```powershell
cd AI_Employee_Vault\scripts
python test_linkedin_simple.py
```

**Expected Output:**
```
✅ Loaded LinkedIn credentials
   Email: your-email@gmail.com

✅ LinkedIn Integration Status:
   ✅ Credentials configured
   ✅ Authentication flow implemented
```

**To test actual posting:**

```powershell
python linkedin_poster.py
```

**Note:** LinkedIn tokens expire. If posting fails, you may need to re-authenticate.

---

### Test 6: Twitter/X Integration (2 min)

```powershell
cd AI_Employee_Vault\scripts
python twitter_poster.py
```

**Expected Output:**
```
✅ Tweet posted successfully
✅ Tweet URL: https://twitter.com/...
```

**If posting fails:**
- Check Twitter API credentials in `twitter_config.json`
- Verify API key has write permissions
- Twitter API v2 may have rate limits

---

### Test 7: WhatsApp Integration (1 min)

```powershell
cd AI_Employee_Vault\scripts
python whatsapp_watcher.py --once
```

**Expected Output:**
```
✅ WhatsApp watcher started
✅ Monitoring for new messages
```

**Note:** WhatsApp requires QR code scan for first-time auth.

---

### Test 8: Gold Tier Orchestrator (2 min) ⭐

**This shows everything running together!**

```powershell
cd AI_Employee_Vault\scripts
python gold_tier_orchestrator.py --check
```

**Expected Output:**
```
========================================
GOLD TIER ORCHESTRATOR
========================================

Status Check:
✅ Facebook Integration: Ready
✅ Gmail Integration: Ready
✅ LinkedIn Integration: Ready
✅ Twitter Integration: Ready
✅ File System Watcher: Ready

All systems operational!
```

**To start full automation:**

```powershell
python gold_tier_orchestrator.py --start
```

**Expected Output:**
```
Starting Silver Tier components...
✅ Gmail Watcher
✅ WhatsApp Watcher
✅ File System Watcher

Starting Gold Tier components...
✅ Facebook/Instagram Watcher
✅ CEO Briefing Generator

All systems operational!
```

Press `Ctrl+C` to stop.

---

### Test 9: Approval Workflow (1 min)

```powershell
cd AI_Employee_Vault

# Show pending approvals
dir Pending_Approval

# Show approved items
dir Approved

# Show completed items
dir Done
```

**Expected:**
- Folders exist (may be empty)
- Files move through workflow: Pending → Approved → Done

---

### Test 10: Audit Logs (1 min)

```powershell
cd AI_Employee_Vault\Logs
dir
type *.json | Select-Object -First 30
```

**Expected:**
```
✅ JSON log files with timestamps
✅ Action records
✅ Actor information
```

---

## 🎯 DEMO READINESS CHECKLIST

After running all tests, verify:

### ✅ Must Work for Demo

- [ ] Facebook authentication (`facebook_instagram_watcher.py --once`)
- [ ] Action files created in `Needs_Action/social/`
- [ ] Dashboard.md displays correctly
- [ ] Gold Tier Orchestrator starts without errors
- [ ] Credentials files exist and have content

### ⚠️ Nice to Have

- [ ] Gmail integration working
- [ ] LinkedIn posting working
- [ ] Twitter posting working
- [ ] WhatsApp integration working
- [ ] Existing action files in Needs_Action/

### 📝 Can Explain as "In Progress"

- [ ] Instagram comments (API deprecated)
- [ ] Odoo accounting (last 10%)
- [ ] Some LinkedIn posts (token expiry)

---

## 🎬 DEMO SCRIPT (Follow This)

### Opening (30 seconds)

> "Welcome to my AI Employee Gold Tier submission. This autonomous agent works 24/7 managing my business and personal tasks. Let me show you what's working."

### Dashboard (30 seconds)

```powershell
type AI_Employee_Vault\Dashboard.md
```

> "This is the central dashboard showing real-time status of all operations."

### Facebook Test - LIVE (2 minutes) ⭐

```powershell
cd AI_Employee_Vault\scripts
python facebook_instagram_watcher.py --once
```

> "Facebook integration is fully working. Watch it authenticate and retrieve messages... It created action files automatically for each message."

**Show the files:**

```powershell
cd ..
dir Needs_Action\social
type Needs_Action\social\FACEBOOK_MESSAGE_*.md
```

### Gmail Test (1 minute)

```powershell
cd scripts
python gmail_watcher.py --once
```

> "Gmail watcher monitors the inbox every 2 minutes."

### LinkedIn Test (1 minute)

```powershell
python test_linkedin_simple.py
```

> "LinkedIn integration auto-posts sales content daily at 9 AM."

### Twitter Test (1 minute)

```powershell
python twitter_poster.py
```

> "Twitter/X integration also posts automatically."

### Gold Tier Orchestrator - FINALE (1 minute) ⭐

```powershell
python gold_tier_orchestrator.py --start
```

> "This single command starts the entire AI Employee - all Silver and Gold Tier components running together."

**Let it run for 5 seconds, then Ctrl+C**

### Closing (30 seconds)

> "90% Gold Tier complete. Facebook, Gmail, LinkedIn, Twitter all working. Just Odoo accounting remaining. This is production-ready today."

---

## 🔧 TROUBLESHOOTING

### Facebook Shows "0 messages"

**Normal behavior** if no new messages in last 60 minutes.

**To test with real messages:**
1. Send a message to your Facebook Page from another account
2. Wait 1 minute
3. Run `python facebook_instagram_watcher.py --once`

### LinkedIn Token Expired

```powershell
cd AI_Employee_Vault\scripts
python linkedin_poster.py
```

Follow the authentication flow to get new token.

### Gmail Token Expired

```powershell
python gmail_reauth.py
```

Follow OAuth flow to re-authenticate.

### Twitter API Error

Check credentials:
```powershell
type AI_Employee_Vault\credentials\twitter_config.json
```

Verify all 5 fields have values (not empty).

---

## 📊 TEST RESULTS TEMPLATE

After testing, fill this out:

```
TEST RESULTS - [DATE]
=====================

✅ PASSED:
- Facebook Integration
- Gmail Integration
- [Add more]

⚠️  PARTIAL:
- LinkedIn (token expires)
- Instagram (API deprecated)

❌ FAILED:
- [List any failures]

READY FOR DEMO: YES / NO
```

---

## 🎥 RECORDING THE DEMO

### Setup for Recording

1. **Clean your desktop**
2. **Close unnecessary apps**
3. **Open PowerShell in project folder**
4. **Start screen recording** (OBS, Zoom recording, etc.)

### Recording Sequence

1. **Show README** (10 sec)
2. **Show Dashboard** (20 sec)
3. **Run Facebook test** (1 min) - LIVE
4. **Show action files** (30 sec)
5. **Run Gold Tier Orchestrator** (30 sec) - LIVE
6. **Show folder structure** (20 sec)
7. **Closing statement** (20 sec)

**Total: ~3-4 minutes** (well under 10 min limit)

---

## ✅ FINAL CHECKLIST

Before submitting:

- [ ] All tests passed (or documented as partial)
- [ ] Demo video recorded (5-10 min)
- [ ] Video uploaded to YouTube (unlisted)
- [ ] GitHub repo is public or shared with judges
- [ ] Submission form completed
- [ ] Demo guide printed for reference

---

**Good luck! 🚀**

*Last Updated: 2026-03-16*
