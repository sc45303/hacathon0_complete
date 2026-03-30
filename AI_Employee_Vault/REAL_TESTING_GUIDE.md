# 🧪 GOLD TIER - REAL TESTING GUIDE

**Complete Guide to Get API Credentials and Test with Real Accounts**

---

## 📋 TABLE OF CONTENTS

1. [Gmail API - Get Credentials](#gmail-api)
2. [LinkedIn API - Get Credentials](#linkedin-api)
3. [Twitter/X API - Get Credentials](#twitterx-api)
4. [Facebook/Instagram API - Get Credentials](#facebookinstagram-api)
5. [Odoo - Setup Locally](#odoo-setup)
6. [Test Each Integration](#test-each-integration)
7. [Run Complete Gold Tier](#run-complete-gold-tier)

---

## 📧 GMAIL API {#gmail-api}

### **Step 1: Create Google Cloud Project**

1. Go to: https://console.cloud.google.com/
2. Click "Create Project" (or select existing)
3. Project name: `AI Employee`
4. Click "Create"

### **Step 2: Enable Gmail API**

1. In your project, go to "APIs & Services" → "Library"
2. Search for "Gmail API"
3. Click "Gmail API" → "Enable"

### **Step 3: Create OAuth Credentials**

1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "OAuth client ID"
3. Application type: **Desktop app**
4. Name: `AI Employee Gmail`
5. Click "Create"

### **Step 4: Download Credentials**

1. Click download icon (⬇️) next to your credentials
2. Save as: `credentials/gmail_credentials.json`

### **Step 5: First-Time Authentication**

```bash
cd AI_Employee_Vault/scripts

# Run Gmail watcher (will open browser for auth)
python gmail_watcher_enhanced.py --once
```

**Browser opens:**
1. Sign in with your Gmail account
2. Click "Allow" permissions
3. Token saved to: `credentials/gmail_token.json`

### **Step 6: Test Real Email Sending**

```bash
# Send test email
python qwen_employee.py "Send email to your-email@gmail.com about Test with message Testing Gold Tier AI Employee"

# Check your Gmail inbox - email should arrive!
```

**Expected Result:**
```
✅ Email detected in Gmail
✅ Draft created
✅ You approve
✅ Email sent via Gmail API
✅ Received in inbox
```

---

## 💼 LINKEDIN API {#linkedin-api}

### **Step 1: Create LinkedIn App**

1. Go to: https://www.linkedin.com/developers/apps
2. Click "Create app"
3. Select your LinkedIn Page (must be admin)
4. App name: `AI Employee LinkedIn`
5. Fill in required fields

### **Step 2: Get Credentials**

1. In your app dashboard, go to "Auth" tab
2. Copy:
   - Client ID
   - Client Secret

### **Step 3: Configure Redirect URL**

1. Add redirect URL: `https://localhost:8080/callback`
2. Save

### **Step 4: Get Access Token**

**Option A: Use OAuth Tool (Easier)**

1. Go to: https://linkedin-easy-posts.vercel.app/
2. Connect your LinkedIn
3. Copy access token

**Option B: Manual OAuth Flow**

```bash
# Open browser to:
https://www.linkedin.com/oauth/v2/authorization?response_type=code&client_id=YOUR_CLIENT_ID&redirect_uri=https://localhost:8080&scope=w_member_social

# After authorization, copy code from URL
# Exchange code for token using curl
```

### **Step 5: Create Credentials File**

Create `credentials/linkedin_config.json`:

```json
{
  "client_id": "your_client_id",
  "client_secret": "your_client_secret",
  "access_token": "your_access_token",
  "redirect_uri": "https://localhost:8080"
}
```

### **Step 6: Test Real LinkedIn Post**

```bash
# Create manual post
python linkedin_scheduler_enhanced.py --manual "Testing Gold Tier AI Employee! 🚀 #AI #Automation"

# Check Pending_Approval folder
cd ../Pending_Approval
dir LINKEDIN_*.md

# Move to Approved (approve the post)
cd ..
move Pending_Approval\LINKEDIN_*.md Approved\

# Run approval workflow
cd scripts
python approval_workflow.py --run-once

# Check LinkedIn - post should be live!
```

**Expected Result:**
```
✅ Post created in Pending_Approval
✅ You approve by moving to Approved/
✅ Post published to your LinkedIn profile
✅ Visible on linkedin.com/feed
```

---

## 🐦 TWITTER/X API {#twitterx-api}

### **Step 1: Apply for Twitter Developer Account**

1. Go to: https://developer.twitter.com/en/portal/dashboard
2. Click "Apply"
3. Fill in application:
   - Use case: "Automated posting for business"
   - Describe your use case
4. Wait for approval (usually 1-3 days)

### **Step 2: Create Twitter App**

Once approved:

1. Go to: https://developer.twitter.com/en/portal/projects
2. Select your project
3. Click "Create App"
4. App name: `AI Employee Twitter`

### **Step 3: Get API Keys**

In your app dashboard:

1. Go to "Keys and Tokens"
2. Generate/Copy:
   - API Key (Consumer Key)
   - API Key Secret (Consumer Secret)
   - Access Token
   - Access Token Secret
   - Bearer Token

### **Step 4: Create Credentials File**

Create `credentials/twitter_config.json`:

```json
{
  "api_key": "your_api_key_here",
  "api_secret": "your_api_secret_here",
  "access_token": "your_access_token_here",
  "access_token_secret": "your_access_token_secret_here",
  "bearer_token": "your_bearer_token_here"
}
```

### **Step 5: Test Real Tweet**

```bash
# Test connection
cd AI_Employee_Vault/scripts
python twitter_poster.py --test-connection

# Test tweet generation
python twitter_poster.py --test-generate

# Post real tweet (requires approval)
python twitter_poster.py --tweet "Testing Gold Tier AI Employee! 🚀 #AI #Automation #Twitter"

# Check Pending_Approval
cd ../Pending_Approval
dir TWITTER_*.md

# Approve
cd ..
move Pending_Approval\TWITTER_*.md Approved\

# Post
cd scripts
python approval_workflow.py --run-once

# Check Twitter - tweet should be live!
```

**Expected Result:**
```
✅ Tweet created in Pending_Approval
✅ You approve
✅ Tweet posted to your Twitter profile
✅ Visible on twitter.com/yourusername
```

**Note:** If Twitter API access is pending, you can still test the workflow - tweets will be created in Pending_Approval but won't post until API approved.

---

## 📘 FACEBOOK/INSTAGRAM API {#facebookinstagram-api}

### **Step 1: Create Facebook App**

1. Go to: https://developers.facebook.com/apps
2. Click "Create App"
3. App type: **Business**
4. App name: `AI Employee Social`
5. Fill in required details

### **Step 2: Add Instagram Basic Display**

1. In app dashboard, scroll to "Add Products"
2. Find "Instagram Basic Display"
3. Click "Set Up"

### **Step 3: Configure App**

1. Go to Settings → Basic
2. Add:
   - Valid OAuth Redirect URIs: `https://localhost:8080/callback`
   - Privacy Policy URL (can use placeholder)
3. Save changes

### **Step 4: Get Access Token**

**For Facebook Page:**

1. Go to: https://developers.facebook.com/tools/explorer
2. Select your app
3. Click "Get Token" → "Get Page Access Token"
4. Select your Facebook Page
5. Copy access token

**Required Permissions:**
- `pages_manage_posts`
- `pages_read_engagement`
- `instagram_basic`
- `instagram_manage_comments`

### **Step 5: Get Instagram Account ID**

1. Go to Graph API Explorer
2. Query:
```
me?fields=instagram_business_account{id,username}
```
3. Copy the `id` value

### **Step 6: Create Credentials File**

Create `credentials/facebook_config.json`:

```json
{
  "app_id": "your_app_id",
  "app_secret": "your_app_secret",
  "access_token": "your_page_access_token",
  "page_id": "your_page_id",
  "instagram_account_id": "your_ig_account_id"
}
```

### **Step 7: Test Facebook/Instagram Watcher**

```bash
# Test connection
cd AI_Employee_Vault/scripts
python facebook_instagram_watcher.py --once

# Run continuously (monitor for messages/comments)
python facebook_instagram_watcher.py --continuous

# Check Needs_Action/social folder
cd ../Needs_Action/social
dir *.md
```

**Expected Result:**
```
✅ Connected to Facebook Page
✅ Connected to Instagram account
✅ New messages/comments create action files
✅ AI suggests replies
✅ You approve → AI posts reply
```

**Note:** For posting to Facebook/Instagram, you need additional permissions. Start with monitoring first.

---

## 📦 ODOO SETUP {#odoo-setup}

### **Option 1: Local Docker (Recommended for Testing)**

**Step 1: Install Docker**

1. Download: https://www.docker.com/products/docker-desktop
2. Install Docker Desktop
3. Start Docker

**Step 2: Run Odoo**

```bash
# Run Odoo Community
docker run -d \
  -p 8069:8069 \
  --name odoo \
  -v odoo-data:/var/lib/odoo \
  odoo:19.0
```

**Step 3: Access Odoo**

1. Open browser: http://localhost:8069
2. Create database:
   - Database name: `odoo_db`
   - Email: your-email@example.com
   - Password: choose-password
3. Click "Create Database"

**Step 4: Install Accounting**

1. In Odoo, click "Apps"
2. Search "Invoicing"
3. Click "Install" (free module)

**Step 5: Create Credentials File**

Create `credentials/odoo_config.json`:

```json
{
  "url": "http://localhost:8069",
  "database": "odoo_db",
  "username": "admin",
  "password": "your-admin-password"
}
```

**Step 6: Test Odoo Connection**

```bash
cd AI_Employee_Vault/scripts
python odoo_integration.py --test-connection
```

**Expected Result:**
```
✅ Connected to Odoo!
User ID: 2
```

**Step 7: Create Test Invoice**

```bash
# Create invoice
python odoo_integration.py --create-invoice "Test Client" "test@example.com" 100

# Expected output:
✅ Invoice created: INV/2026/001
Amount: $100.00
```

**Step 8: Check in Odoo**

1. Go to: http://localhost:8069
2. Login with admin password
3. Go to Accounting → Customers → Invoices
4. See your test invoice!

---

## 🧪 TEST EACH INTEGRATION {#test-each-integration}

### **Test 1: Gmail Integration**

```bash
cd AI_Employee_Vault/scripts

# Run Gmail watcher
python gmail_watcher_enhanced.py --diagnostic

# Expected: Shows new emails detected

# Send test email
python qwen_employee.py "Send email to your-email@gmail.com about Test Email with message This is a test from Gold Tier AI Employee"

# Check your Gmail inbox
```

**Verify:**
- [ ] Email received in inbox
- [ ] Subject: "Test Email"
- [ ] Body contains: "This is a test from Gold Tier AI Employee"

---

### **Test 2: LinkedIn Integration**

```bash
# Create post
python linkedin_scheduler_enhanced.py --manual "Gold Tier Test Post! Testing AI Employee automation. #AI #Test"

# Approve
cd ../Pending_Approval
move LINKEDIN_*.md Approved\

# Execute
cd ../scripts
python approval_workflow.py --run-once

# Check LinkedIn
```

**Verify:**
- [ ] Post visible on your LinkedIn profile
- [ ] Post content matches
- [ ] Hashtags working

---

### **Test 3: Twitter Integration**

```bash
# Test connection
python twitter_poster.py --test-connection

# Create tweet
python twitter_poster.py --tweet "Gold Tier Test! AI Employee working 24/7. #AI #Automation"

# Approve
cd ../Pending_Approval
move TWITTER_*.md Approved\

# Execute
cd ../scripts
python approval_workflow.py --run-once

# Check Twitter
```

**Verify:**
- [ ] Tweet visible on your Twitter profile
- [ ] Tweet content matches
- [ ] Hashtags working

---

### **Test 4: Facebook/Instagram Integration**

```bash
# Run watcher
python facebook_instagram_watcher.py --once

# Check for new activity
cd ../Needs_Action/social
dir *.md

# If files created, review and approve
```

**Verify:**
- [ ] Connected to Facebook Page
- [ ] Connected to Instagram account
- [ ] Messages/comments detected
- [ ] Action files created

---

### **Test 5: Odoo Integration**

```bash
# Test connection
python odoo_integration.py --test-connection

# Create invoice
python odoo_integration.py --create-invoice "Test Client" "client@test.com" 500

# Generate revenue report
python odoo_integration.py --revenue-report

# Check report
cd ../Briefings
type revenue_report_*.md
```

**Verify:**
- [ ] Connected to Odoo
- [ ] Invoice created (check in Odoo UI)
- [ ] Revenue report generated

---

### **Test 6: CEO Briefing Generation**

```bash
# Generate briefing
python ceo_briefing_generator.py --type weekly --days 7

# Check briefing
cd ../Briefings
type CEO_Briefing_*.md
```

**Verify:**
- [ ] Briefing generated
- [ ] Contains revenue data (from Odoo)
- [ ] Contains email stats
- [ ] Contains social media stats
- [ ] Contains recommendations

---

### **Test 7: Error Recovery**

```bash
# Test retry logic
python error_recovery.py --test-retry

# Test circuit breaker
python error_recovery.py --test-circuit-breaker

# Generate report
python error_recovery.py --report
```

**Verify:**
- [ ] Retry logic works (3 attempts)
- [ ] Circuit breaker opens after failures
- [ ] Recovery report generated

---

### **Test 8: Ralph Wiggum Loop**

```bash
# Run one iteration
python ralph_wiggum_loop.py --once

# Run with max iterations
python ralph_wiggum_loop.py --max-iterations 3 --delay 10

# Check completion report
cd ../Briefings
type Ralph_Loop_Report_*.md
```

**Verify:**
- [ ] Loop runs iterations
- [ ] Tasks processed
- [ ] Completion report generated

---

## 🚀 RUN COMPLETE GOLD TIER {#run-complete-gold-tier}

### **Step 1: Start Gold Tier Orchestrator**

```bash
cd AI_Employee_Vault/scripts

# Start everything (Silver + Gold)
python gold_tier_orchestrator.py --start
```

### **Step 2: Check Status**

```bash
# In another terminal
python gold_tier_orchestrator.py --status
```

**Expected Output:**
```
Gold Tier AI Employee Status
============================================================
Running: True

Components:
  🟢 gmail_watcher: Running (2 min)
  🟢 linkedin_scheduler: Running (1 min)
  🟢 qwen_reasoning: Running (30 sec)
  🟢 approval_workflow: Running (1 min)
  🟢 plan_executor: Running (30 sec)
  🟢 twitter_poster: Running (2 hr)
  🟢 facebook_instagram_watcher: Running (5 min)
  🟢 odoo_integration: Running (10 min)
  🟢 ceo_briefing: Scheduled (Monday 8 AM)
  🟢 error_recovery: Running (1 hr)
  🟢 ralph_loop: Running (continuous)
============================================================
```

### **Step 3: Let It Run**

Leave it running for 1-2 hours and observe:

1. **Check Logs:**
```bash
cd AI_Employee_Vault/Logs
type gold_tier_orchestrator.log
```

2. **Check Dashboard:**
```bash
cd AI_Employee_Vault
type Dashboard.md
```

3. **Check New Files:**
```bash
# Check Needs_Action
dir Needs_Action\*.md

# Check Done
dir Done\email\*.md
dir Done\social\linkedin\*.md
```

### **Step 4: Stop When Done**

```bash
# Graceful shutdown
python gold_tier_orchestrator.py --stop

# Or press Ctrl+C
```

---

## ✅ TESTING CHECKLIST

**API Credentials:**
- [ ] Gmail API configured
- [ ] LinkedIn API configured
- [ ] Twitter API configured (or pending approval)
- [ ] Facebook/Instagram API configured
- [ ] Odoo deployed and configured

**Integration Tests:**
- [ ] Gmail: Email sent and received
- [ ] LinkedIn: Post published
- [ ] Twitter: Tweet posted
- [ ] Facebook/Instagram: Messages detected
- [ ] Odoo: Invoice created
- [ ] CEO Briefing: Generated with real data
- [ ] Error Recovery: Tested
- [ ] Ralph Loop: Tested

**Full System:**
- [ ] Gold Tier orchestrator starts
- [ ] All components running
- [ ] Logs being created
- [ ] Dashboard updating
- [ ] Real work getting done

---

## 🐛 TROUBLESHOOTING

### **"Module not found"**

```bash
# Install missing modules
pip install tweepy facebook-business requests google-auth google-auth-oauthlib
```

### **"API credentials invalid"**

- Double-check credentials in JSON files
- Ensure tokens haven't expired
- Re-authenticate if needed

### **"Odoo connection failed"**

```bash
# Check if Odoo is running
docker ps | grep odoo

# If not running:
docker start odoo

# Check logs:
docker logs odoo
```

### **"LinkedIn post failed"**

- Ensure you're admin of LinkedIn Page
- Check access token hasn't expired
- Verify redirect URL matches

### **"Twitter API pending"**

- You can still test workflow without posting
- Tweets created in Pending_Approval
- Will post once API approved

---

## 📊 REAL USE EXAMPLE

**Complete Workflow - Client Invoice:**

```
1. Client emails: "Please send invoice for Project X"
   ↓
2. Gmail Watcher detects (2 min interval)
   ↓
3. Creates: Needs_Action/email/EMAIL_invoice_request.md
   ↓
4. Qwen Reasoning reads (30 sec interval)
   ↓
5. Creates: Plans/PLAN_invoice_project_x.md
   ↓
6. Odoo Integration executes (10 min interval)
   - create_invoice("Client", "email", 2000, "Project X")
   - Returns: INV/2026/001
   ↓
7. Creates: Pending_Approval/INVOICE_001.md
   ↓
8. You approve (move to Approved/)
   ↓
9. Approval Workflow executes (1 min interval)
   - Sends invoice via Gmail
   - Marks as sent in Odoo
   ↓
10. Moves to: Done/email/EMAIL_*.md
    ↓
11. Audit log created
    ↓
12. Next Monday: CEO Briefing includes "$2000 revenue"
```

**Total Time:** 10 minutes (mostly your approval time)  
**Without AI:** 2+ hours manual work

---

## 🎯 NEXT STEPS

1. **Get API credentials** (1-2 hours)
2. **Configure credentials files** (30 min)
3. **Test each integration** (1 hour)
4. **Run complete Gold Tier** (2+ hours observation)
5. **Deploy for daily use** (ongoing)

---

**Ready to test with real accounts!** 🚀

*Gold Tier Real Testing Guide*  
*Hackathon 0 - Personal AI Employee FTE*
