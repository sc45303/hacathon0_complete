# 🔑 CREDENTIALS SETUP - QUICK GUIDE

**Get All API Credentials in 1 Hour**

---

## ⚡ QUICK START

### **Step 1: Create Credentials Folder**

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs
mkdir credentials
cd credentials
```

### **Step 2: Create Empty Credential Files**

```bash
# Gmail
echo {} > gmail_credentials.json

# LinkedIn
echo {} > linkedin_config.json

# Twitter/X
echo {} > twitter_config.json

# Facebook/Instagram
echo {} > facebook_config.json

# Odoo
echo {} > odoo_config.json
```

### **Step 3: Fill in Credentials**

Use the templates below 👇

---

## 📧 GMAIL CREDENTIALS

**Get from:** https://console.cloud.google.com/

**Steps:**
1. Create new project (or select existing)
2. Enable Gmail API
3. Create OAuth credentials (Desktop app)
4. Download JSON

**File:** `credentials/gmail_credentials.json`

```json
{
  "installed": {
    "client_id": "YOUR_CLIENT_ID.apps.googleusercontent.com",
    "project_id": "your-project-id",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "client_secret": "YOUR_CLIENT_SECRET",
    "redirect_uris": ["http://localhost"]
  }
}
```

**Time:** 10 minutes  
**First-time auth:** Run `python gmail_watcher_enhanced.py --once` to generate `gmail_token.json`

---

## 💼 LINKEDIN CREDENTIALS

**Get from:** https://www.linkedin.com/developers/apps

**Steps:**
1. Create app (must be LinkedIn Page admin)
2. Go to Auth tab
3. Copy Client ID and Secret
4. Get access token

**File:** `credentials/linkedin_config.json`

```json
{
  "client_id": "your_client_id",
  "client_secret": "your_client_secret",
  "access_token": "your_access_token",
  "redirect_uri": "https://localhost:8080"
}
```

**Get Access Token (Easy Way):**
1. Go to: https://linkedin-easy-posts.vercel.app/
2. Connect LinkedIn
3. Copy access token

**Time:** 15 minutes

---

## 🐦 TWITTER/X CREDENTIALS

**Get from:** https://developer.twitter.com/en/portal/dashboard

**Steps:**
1. Apply for developer account (1-3 days approval)
2. Create project and app
3. Generate keys and tokens

**File:** `credentials/twitter_config.json`

```json
{
  "api_key": "your_api_key",
  "api_secret": "your_api_secret",
  "access_token": "your_access_token",
  "access_token_secret": "your_access_token_secret",
  "bearer_token": "your_bearer_token"
}
```

**Time:** 30 minutes + 1-3 days for approval

**While Waiting:**
- Workflow still works (creates Pending_Approval files)
- Just can't post until API approved

---

## 📘 FACEBOOK/INSTAGRAM CREDENTIALS

**Get from:** https://developers.facebook.com/apps

**Steps:**
1. Create Business app
2. Add Instagram Basic Display product
3. Configure OAuth redirect
4. Get Page Access Token

**File:** `credentials/facebook_config.json`

```json
{
  "app_id": "your_app_id",
  "app_secret": "your_app_secret",
  "access_token": "your_page_access_token",
  "page_id": "your_facebook_page_id",
  "instagram_account_id": "your_instagram_account_id"
}
```

**Get Page Access Token:**
1. Go to: https://developers.facebook.com/tools/explorer
2. Select your app
3. Click "Get Token" → "Get Page Access Token"
4. Select your Page
5. Copy token

**Get Instagram Account ID:**
1. In Graph API Explorer, query:
   ```
   me?fields=instagram_business_account{id,username}
   ```
2. Copy the `id` value

**Time:** 20 minutes

---

## 📦 ODOO CREDENTIALS

**Setup:** Local Docker (no external API needed)

**Steps:**
1. Install Docker Desktop
2. Run: `docker run -d -p 8069:8069 --name odoo odoo:19.0`
3. Open: http://localhost:8069
4. Create database
5. Install Invoicing app

**File:** `credentials/odoo_config.json`

```json
{
  "url": "http://localhost:8069",
  "database": "odoo_db",
  "username": "admin",
  "password": "your-admin-password"
}
```

**Time:** 15 minutes

---

## ✅ VERIFICATION CHECKLIST

After creating all credential files:

```bash
cd credentials

# Check all files exist
dir *.json

# Expected:
# gmail_credentials.json
# linkedin_config.json
# twitter_config.json
# facebook_config.json
# odoo_config.json
```

**Test Each:**

```bash
cd ../AI_Employee_Vault/scripts

# Gmail
python gmail_watcher_enhanced.py --once

# LinkedIn
python linkedin_scheduler_enhanced.py --test-connection

# Twitter
python twitter_poster.py --test-connection

# Facebook/Instagram
python facebook_instagram_watcher.py --once

# Odoo
python odoo_integration.py --test-connection
```

---

## 🔒 SECURITY REMINDERS

**NEVER:**
- ❌ Commit credentials to Git
- ❌ Share credential files
- ❌ Post credentials online
- ❌ Email credentials

**ALWAYS:**
- ✅ Keep `.env` file secure
- ✅ Use environment variables
- ✅ Rotate credentials monthly
- ✅ Use separate test accounts when possible

**Check .gitignore:**

```bash
# In project root
type .gitignore

# Should include:
credentials/*.json
.env
*.token
```

---

## 🎯 QUICK REFERENCE TABLE

| Service | Where to Get | Time | Test Command |
|---------|-------------|------|--------------|
| Gmail | Google Cloud Console | 10 min | `python gmail_watcher_enhanced.py --once` |
| LinkedIn | LinkedIn Developers | 15 min | `python linkedin_scheduler_enhanced.py --test-connection` |
| Twitter/X | Twitter Developer | 30 min + approval | `python twitter_poster.py --test-connection` |
| Facebook/IG | Facebook Developers | 20 min | `python facebook_instagram_watcher.py --once` |
| Odoo | Local Docker | 15 min | `python odoo_integration.py --test-connection` |

**Total Time:** ~1.5 hours (excluding Twitter approval wait)

---

## 📚 DETAILED GUIDES

For step-by-step screenshots and detailed instructions:

- **Gmail:** `REAL_TESTING_GUIDE.md` - Gmail API section
- **LinkedIn:** `REAL_TESTING_GUIDE.md` - LinkedIn API section
- **Twitter:** `REAL_TESTING_GUIDE.md` - Twitter API section
- **Facebook/IG:** `REAL_TESTING_GUIDE.md` - Facebook API section
- **Odoo:** `ODOO_SETUP_GUIDE.md` - Complete setup

---

**Credentials Ready!** 🔑

*Now you can test with real accounts!*

---

*Credentials Quick Guide*  
*Gold Tier AI Employee - Hackathon 0*
