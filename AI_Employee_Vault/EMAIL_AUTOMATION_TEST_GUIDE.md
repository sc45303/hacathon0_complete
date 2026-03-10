# Email Automation Testing Guide

**Purpose:** Test complete email automation workflow - from receiving emails to auto-replying

**Status:** Silver Tier Feature - Gmail Watcher + Auto Executor + Approval Workflow

---

## 🎯 What We're Testing

### Complete Email Automation Flow:
```
1. Email arrives in Gmail Inbox
2. Gmail Watcher detects it (every 2 minutes)
3. Creates EMAIL_<id>.md file in Needs_Action/email/
4. Auto Executor runs (every 5 minutes)
5. Qwen Code reads email, creates reply plan
6. Creates approval request (for sending emails)
7. Human approves by moving file to Approved/
8. Approval Processor sends email automatically
9. Files moved to Done/email/
10. Dashboard updated, logs created
```

---

## 📋 Prerequisites Checklist

Before testing, verify these are ready:

### 1. Gmail API Credentials Setup

- [ ] Google Cloud Project created
- [ ] Gmail API enabled
- [ ] OAuth 2.0 credentials created
- [ ] `credentials/gmail_credentials.json` file exists

**If you don't have credentials yet, see setup instructions below.**

### 2. Required Files Exist

- [ ] `scripts/gmail_watcher.py` ✅ (Already exists)
- [ ] `scripts/auto_executor.py` ✅ (Already exists)
- [ ] `scripts/approval_processor.py` ✅ (Already exists)
- [ ] `scripts/orchestrator.py` ✅ (Already exists)
- [ ] `scripts/plan_generator.py` ✅ (Already exists)

### 3. Required Folders Exist

- [ ] `Needs_Action/email/` folder
- [ ] `Pending_Approval/` folder
- [ ] `Approved/` folder
- [ ] `Done/email/` folder
- [ ] `credentials/` folder

### 4. Python Dependencies Installed

```bash
pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client
```

---

## 🚀 Step-by-Step Testing

### PHASE 1: Setup Gmail Credentials (First Time Only)

#### Step 1.1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click "Create Project"
3. Name it: "AI Employee Gmail"
4. Click "Create"

#### Step 1.2: Enable Gmail API

1. In your project, go to "APIs & Services" > "Library"
2. Search for "Gmail API"
3. Click on it and press "Enable"

#### Step 1.3: Create OAuth Credentials

1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "OAuth client ID"
3. Application type: **Other**
4. Name: "AI Employee"
5. Click "Create"
6. **Download the JSON file** - this is your `gmail_credentials.json`

#### Step 1.4: Place Credentials File

```bash
# Create credentials folder
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault
mkdir credentials

# Copy your downloaded credentials.json to:
# C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\credentials\gmail_credentials.json
```

#### Step 1.5: Test Gmail Connection

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python gmail_watcher.py --diagnostic
```

**Expected Output:**
```
Running Gmail Watcher diagnostic...
Connected to Gmail as: your-email@gmail.com
Found X new emails
```

**First Time OAuth:**
- It will show a URL
- Open URL in browser
- Login with your Gmail account
- Grant permissions
- Copy the authorization code
- Paste it in the terminal

---

### PHASE 2: Test Gmail Watcher (Single Run)

#### Step 2.1: Start Gmail Watcher (Once Mode)

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python gmail_watcher.py --once --interval 30
```

**Expected Output:**
```
2026-03-03 10:00:00 - GmailWatcher - INFO - Starting Gmail Watcher
2026-03-03 10:00:01 - GmailWatcher - INFO - Loaded existing Gmail token
2026-03-03 10:00:02 - GmailWatcher - INFO - Gmail API service initialized
2026-03-03 10:00:02 - GmailWatcher - INFO - Checking for emails every 30 seconds
2026-03-03 10:00:03 - GmailWatcher - INFO - Found 3 new emails
2026-03-03 10:00:04 - GmailWatcher - INFO - Created action file: EMAIL_abc123.md
2026-03-03 10:00:05 - GmailWatcher - INFO - Single run complete
```

#### Step 2.2: Verify Action Files Created

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault
dir Needs_Action\email\
```

**Expected:** You should see files like:
```
EMAIL_abc123.md
EMAIL_def456.md
EMAIL_ghi789.md
```

#### Step 2.3: Check Email File Content

```bash
type Needs_Action\email\EMAIL_abc123.md
```

**Expected Content:**
```markdown
---
type: email
from: sender@example.com
to: You
subject: Test Email Subject
received: 2026-03-03T10:00:00
priority: normal
status: pending
gmail_id: abc123
---

## Email Content

[Full email body text here]

## Suggested Actions

- [ ] Reply to sender
- [ ] Forward to relevant party
- [ ] Archive after processing

## Notes

_Add your notes here_
```

#### Step 2.4: Check Logs

```bash
type Logs\2026-03-03.json
```

**Expected:** Email received entries with timestamps, sender info, priority.

---

### PHASE 3: Test Auto Executor Processing

#### Step 3.1: Run Auto Executor (Once Mode)

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python auto_executor.py --once
```

**Expected Output:**
```
2026-03-03 10:05:00 - AutoExecutor - INFO - Starting Auto Executor
2026-03-03 10:05:01 - AutoExecutor - INFO - Found 3 files to process
2026-03-03 10:05:02 - AutoExecutor - INFO - Running orchestrator...
2026-03-03 10:05:05 - AutoExecutor - INFO - Orchestrator completed successfully
2026-03-03 10:05:06 - AutoExecutor - INFO - Running plan generator...
2026-03-03 10:05:10 - AutoExecutor - INFO - Plan generator completed successfully
2026-03-03 10:05:11 - AutoExecutor - INFO - Task description: Process all emails in Needs_Action/email/...
2026-03-03 10:05:12 - AutoExecutor - INFO - Using Qwen Code at: C:\Users\Pcw\AppData\Roaming\npm\qwen.cmd
2026-03-03 10:05:13 - AutoExecutor - INFO - Starting Ralph Wiggum loop...
2026-03-03 10:05:14 - AutoExecutor - INFO - === Iteration 1/10 ===
[Qwen Code executes and processes emails]
2026-03-03 10:08:00 - AutoExecutor - INFO - Task completed in iteration 1
2026-03-03 10:08:01 - AutoExecutor - INFO - Moved EMAIL_abc123.md to Done/
2026-03-03 10:08:02 - AutoExecutor - INFO - Dashboard updated
2026-03-03 10:08:03 - AutoExecutor - INFO - === Auto Executor Complete ===
```

#### Step 3.2: Verify Files Moved to Done

```bash
dir Done\email\
```

**Expected:** Email files should be moved from `Needs_Action/email/` to `Done/email/`

#### Step 3.3: Check Dashboard Updated

```bash
type Dashboard.md
```

**Expected:** New activity entries showing email processing.

#### Step 3.4: Check Qwen's Work

Look in these folders to see what Qwen created:

```bash
# Check Plans folder
dir Plans\

# Check if any approval requests were created
dir Pending_Approval\
```

---

### PHASE 4: Test Email Reply Workflow (With Approval)

This tests the **Human-in-the-Loop** pattern for sending emails.

#### Step 4.1: Create a Test Email That Needs Reply

Drop a new email file manually (or wait for Gmail Watcher):

```bash
# Create test email file
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\Needs_Action\email

# Create file with test content (use a text editor or this command)
```

Create file: `Needs_Action/email/EMAIL_test_reply.md`

```markdown
---
type: email
from: client@example.com
to: You
subject: Project Update Request
received: 2026-03-03T11:00:00
priority: high
status: pending
gmail_id: test_reply_001
---

## Email Content

Hi,

Can you please send me the latest project update? I need to review the progress before our meeting on Friday.

Thanks,
Client

## Suggested Actions

- [ ] Reply to sender with project update
- [ ] Attach latest progress report

## Notes

This requires a reply with project status information.
```

#### Step 4.2: Run Auto Executor

```bash
cd scripts
python auto_executor.py --once
```

**Expected:** Qwen Code will:
1. Read the email
2. Create a plan for replying
3. **Create an approval request** in `Pending_Approval/` (because sending emails requires approval)

#### Step 4.3: Check Approval Request

```bash
cd ..
dir Pending_Approval\
type Pending_Approval\APPROVAL_email_send_*.md
```

**Expected Content:**
```markdown
---
type: approval_request
action: email_send
to: client@example.com
subject: Re: Project Update Request
created: 2026-03-03T11:05:00
expires: 2026-03-04T11:05:00
status: pending
---

## Email Draft

Hi Client,

Thank you for your email. Here's the latest project update:

[Qwen Code will draft the reply here]

Best regards,
Your Name

## To Approve

1. Review the email draft above
2. Move this file to the `/Approved` folder
3. The AI will send the email automatically

## To Reject

1. Move this file to the `/Rejected` folder
2. Add comments explaining why

---
*Created by AI Employee - Silver Tier*
```

#### Step 4.4: Approve the Email (Human Decision)

**To approve and send the email:**

```bash
# Move file from Pending_Approval to Approved
move Pending_Approval\APPROVAL_email_send_*.md Approved\
```

**To reject:**

```bash
# Move to Rejected instead
move Pending_Approval\APPROVAL_email_send_*.md Rejected\
```

#### Step 4.5: Run Approval Processor

```bash
cd scripts
python approval_processor.py --once
```

**Expected Output:**
```
2026-03-03 11:10:00 - ApprovalProcessor - INFO - Starting Approval Processor
2026-03-03 11:10:01 - ApprovalProcessor - INFO - Found 1 approved files to process
2026-03-03 11:10:02 - ApprovalProcessor - INFO - Executing action: email_send
2026-03-03 11:10:03 - ApprovalProcessor - INFO - Sending email to client@example.com
[Email would be sent here]
2026-03-03 11:10:04 - ApprovalProcessor - INFO - Moved APPROVAL_*.md to Done/approvals/
2026-03-03 11:10:05 - ApprovalProcessor - INFO - Processed and archived: APPROVAL_email_send_*.md
```

#### Step 4.6: Verify Email Sent

Check logs:
```bash
type ..\Logs\2026-03-03.json
```

Check Done folder:
```bash
dir ..\Done\approvals\
```

---

### PHASE 5: Test Continuous Automation (24/7 Mode)

Now test the full automation running continuously.

#### Step 5.1: Start All Services

Open **3 separate terminal windows**:

**Terminal 1 - Gmail Watcher:**
```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python gmail_watcher.py --interval 120
```

**Terminal 2 - Approval Processor:**
```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python approval_processor.py
```

**Terminal 3 - Auto Executor:**
```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python auto_executor.py
```

#### Step 5.2: Send Test Email

From a different email account, send an email to your Gmail with subject:
```
Test: AI Employee Automation
```

Body:
```
This is a test email to verify the AI Employee automation is working.

Please reply with a confirmation.

Thanks!
```

#### Step 5.3: Monitor the Flow

Watch all 3 terminals and verify:

1. **Gmail Watcher (Terminal 1):**
   - Detects new email within 2 minutes
   - Creates `EMAIL_<id>.md` file
   - Logs: "Found 1 new emails"

2. **Auto Executor (Terminal 3):**
   - Runs within 5 minutes
   - Processes the email file
   - Qwen Code creates reply draft
   - Creates approval request

3. **Approval Processor (Terminal 2):**
   - Detects approval request (if you moved it to Approved)
   - Executes email send
   - Moves file to Done

#### Step 5.4: Check Final State

```bash
# All files should be in Done folder
dir Needs_Action\email\          # Should be empty
dir Pending_Approval\            # Should be empty (if approved)
dir Done\email\                  # Should have processed emails
dir Done\approvals\              # Should have approval records

# Check Dashboard
type ..\Dashboard.md

# Check Logs
type ..\Logs\2026-03-03.json
```

---

## ✅ Test Checklist

Use this checklist to verify everything works:

### Gmail Watcher Tests
- [ ] Gmail API authentication works
- [ ] Can connect to Gmail successfully
- [ ] Detects new unread emails
- [ ] Creates EMAIL_*.md files in Needs_Action/email/
- [ ] Extracts sender, subject, body correctly
- [ ] Determines priority (high/normal)
- [ ] Creates audit logs
- [ ] Caches processed email IDs (no duplicates)

### Auto Executor Tests
- [ ] Detects files in Needs_Action/email/
- [ ] Runs orchestrator successfully
- [ ] Runs plan generator (if needed)
- [ ] Qwen Code executes with -y flag
- [ ] Creates plans for complex tasks
- [ ] Creates approval requests for email sends
- [ ] Moves files to Done/ after processing
- [ ] Updates Dashboard.md
- [ ] Ralph Wiggum loop works (retries if needed)

### Approval Workflow Tests
- [ ] Approval requests created in Pending_Approval/
- [ ] Can read approval file content
- [ ] Moving to Approved/ triggers execution
- [ ] Moving to Rejected/ archives request
- [ ] Approval processor executes actions
- [ ] Logs approval decisions
- [ ] Moves processed files to Done/approvals/

### End-to-End Tests
- [ ] Email arrives → File created → Processed → Reply drafted → Approval created
- [ ] Human approves → Email sent → All files archived
- [ ] Dashboard updated with all activities
- [ ] Complete audit trail in Logs/YYYY-MM-DD.json

---

## 🔧 Troubleshooting

### Issue: Gmail Watcher can't authenticate

**Solution:**
```bash
# Delete old token and re-authenticate
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\credentials
del gmail_token.json

# Run diagnostic again
python gmail_watcher.py --diagnostic
```

### Issue: Qwen Code not found

**Solution:**
```bash
# Install Qwen Code globally
npm install -g @anthropic-ai/qwen-code

# Or check if it's installed
where qwen

# Verify installation
qwen --version
```

### Issue: Files not moving to Done/

**Check logs:**
```bash
type scripts\logs\auto_executor.log
```

**Common causes:**
- Qwen Code didn't complete (check Qwen output)
- Ralph loop hit max iterations
- File path issues (run from correct directory)

### Issue: Approval processor doesn't send email

**Remember:** The approval processor needs an **Email MCP server** to actually send emails.

**Current status:**
- ✅ Approval workflow works (files move correctly)
- ✅ Draft emails are created by Qwen
- ⚠️ Actual email sending requires Email MCP integration

**For now:** The system creates the draft and approval flow works. To actually send emails, you need to:
1. Implement Email MCP server (Silver Tier feature)
2. Or manually send the drafted email

---

## 📊 Expected Results Summary

After complete testing, you should have:

### Files Created:
```
Needs_Action/email/           - Empty (all processed)
Pending_Approval/             - Empty (all approved/rejected)
Done/email/                   - Processed email files
Done/approvals/               - Approval records
Plans/                        - Execution plans created by Qwen
Logs/2026-03-03.json          - Complete audit trail
```

### Dashboard.md Shows:
- Email processing activities
- Approval decisions
- Tasks completed count

### Logs Show:
- Email received timestamps
- Auto executor runs
- Qwen Code executions
- Approval decisions
- All actions audited

---

## 🎯 Next Steps After Testing

Once email automation is verified:

### 1. Add Email MCP Server (To Actually Send Emails)

Create `mcp-servers/email-mcp/`:
- Implement `send_email` capability
- Implement `draft_email` capability
- Integrate with Gmail API
- Connect to approval processor

### 2. Configure Task Scheduler

Set up Windows Task Scheduler to run Auto Executor every 5 minutes:
```bash
# See scripts/task_scheduler.py for setup
python task_scheduler.py --install
```

### 3. Test LinkedIn Auto-Posting

Similar workflow:
- Create business update in Needs_Action/
- Qwen generates LinkedIn post
- Approval request created
- Human approves
- LinkedIn poster executes

### 4. Test Twitter/X Auto-Posting

Same pattern as LinkedIn.

---

## 📝 Test Report Template

After testing, fill out this report:

```markdown
## Email Automation Test Report

**Date:** 2026-03-03
**Tester:** [Your Name]

### Gmail Watcher
- [ ] Authentication: PASS/FAIL
- [ ] Email detection: PASS/FAIL
- [ ] File creation: PASS/FAIL
- Notes: _______________

### Auto Executor
- [ ] Task detection: PASS/FAIL
- [ ] Qwen execution: PASS/FAIL
- [ ] File movement: PASS/FAIL
- Notes: _______________

### Approval Workflow
- [ ] Approval creation: PASS/FAIL
- [ ] Human approval: PASS/FAIL
- [ ] Execution: PASS/FAIL
- Notes: _______________

### Overall Assessment
- Working: _______________
- Issues: _______________
- Next Steps: _______________
```

---

## 🔐 Security Notes

### Gmail API Permissions

The system requests these permissions:
- `gmail.readonly` - Read emails
- `gmail.modify` - Mark as read, add labels

**Credentials Security:**
- ✅ `gmail_credentials.json` - OAuth client (safe to have client ID/secret)
- ✅ `gmail_token.json` - Your access token (KEEP PRIVATE)
- ⚠️ **NEVER** commit tokens to Git
- ⚠️ **NEVER** share token files

### Approval Workflow Security

- All email sends require human approval (Silver Tier)
- Payment thresholds enforced
- Complete audit trail maintained
- Expiration on all approval requests (24 hours default)

---

**Testing Guide Version:** 1.0
**Last Updated:** 2026-03-03
**Tier:** Silver
**Status:** Ready for Testing
