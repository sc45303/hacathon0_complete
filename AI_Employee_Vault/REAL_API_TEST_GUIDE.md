# 🧪 REAL API TEST GUIDE

**Fresh test files created for real email and LinkedIn testing**

---

## 📧 TEST 1: REAL EMAIL SENDING

### Step 1: Approve the Test Email

```bash
# Move the test email to Approved
move Pending_Approval\EMAIL_REAL_TEST_20260308_011500.md Approved/
```

### Step 2: Wait 60 Seconds

The Approval Processor runs every 60 seconds and will:
- Detect the approved email
- Call real Gmail API
- Send the email to: `mygamingchanal786@gmail.com`

### Step 3: Verify

**Check your Gmail:**
1. Open Gmail inbox
2. Look for email with subject: "REAL TEST - AI Employee Email Automation"
3. Check Sent folder - it should be there!

**Check Logs:**
```bash
type Logs\*.jsonl | findstr "gmail_send_email_real"
```

You should see:
```json
{
  "action": "gmail_send_email_real",
  "sent_via": "real_gmail_api",
  "message_id": "..."
}
```

---

## 💼 TEST 2: REAL LINKEDIN POSTING

### Step 1: Approve the Test Post

```bash
# Move the test post to Approved
move Pending_Approval\LINKEDIN_REAL_TEST_20260308_011500.md Approved/
```

### Step 2: Wait 60 Seconds

The Approval Processor will:
- Detect the approved post
- Open browser via Playwright
- Log into LinkedIn
- Post the content
- Close browser

### Step 3: Verify

**Check LinkedIn:**
1. Go to linkedin.com
2. Go to your profile
3. Look for the post about "AI Employee automation"
4. It should be visible on your profile!

**Check Logs:**
```bash
type Logs\*.jsonl | findstr "linkedin_create_post_real"
```

You should see:
```json
{
  "action": "linkedin_create_post_real",
  "posted_via": "real_linkedin_playwright",
  "posted": true
}
```

---

## ✅ EXPECTED RESULTS

### If Real Email Works:
- ✅ Email arrives in Gmail inbox
- ✅ Email appears in Gmail Sent folder
- ✅ Log shows "real_gmail_api"

### If Real LinkedIn Works:
- ✅ Post appears on LinkedIn profile
- ✅ Post is visible to connections
- ✅ Log shows "real_linkedin_playwright"

### If Fallback to Mock:
- ⚠️ Email doesn't arrive (mock response)
- ⚠️ Post doesn't appear (mock URL)
- ⚠️ Log shows "mock_no_credentials" or "mock_error_fallback"

---

## 🔧 TROUBLESHOOTING

### Email Not Sent?

```bash
# Check if Gmail token exists
ls credentials\gmail_token.json

# Check logs for errors
type Logs\*.jsonl | findstr "gmail"
```

### LinkedIn Not Posted?

```bash
# Check if LinkedIn credentials exist
ls credentials\linkedin_credentials.json

# Check logs for errors
type Logs\*.jsonl | findstr "linkedin"
```

### Approval Processor Not Running?

```bash
# Run it manually
cd AI_Employee_Vault/scripts
python approval_workflow.py --run-once
```

---

## 📝 TEST FILES CREATED

| File | Purpose | Destination |
|------|---------|-------------|
| `EMAIL_REAL_TEST_20260308_011500.md` | Real email test | mygamingchanal786@gmail.com |
| `LINKEDIN_REAL_TEST_20260308_011500.md` | Real LinkedIn test | Your LinkedIn profile |

---

## 🎯 QUICK TEST COMMANDS

```bash
# Test both at once
move Pending_Approval\EMAIL_REAL_TEST_20260308_011500.md Approved/
move Pending_Approval\LINKEDIN_REAL_TEST_20260308_011500.md Approved/

# Wait 2 minutes
# Check Gmail inbox
# Check LinkedIn profile
```

---

## 🎉 SUCCESS CRITERIA

**Full Success:**
- ✅ Email received in Gmail
- ✅ Post visible on LinkedIn
- ✅ Logs show "real_*" entries

**Partial Success (Fallback):**
- ⚠️ Mock responses (no real email/post)
- ⚠️ Logs show "mock_*" entries
- ⚠️ Means credentials missing or API error

---

**Ready to test! Move the files to Approved/ and watch the magic happen! 🚀**

---

*Generated: 2026-03-08 01:15 AM*  
*AI Employee Silver Tier*  
*Real API Test Guide*
