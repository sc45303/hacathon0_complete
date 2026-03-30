# 🔑 COMPLETE CREDENTIALS GUIDE - ALL PLATFORMS

**One-Stop Shop for All API Credentials**

---

## 📋 WHAT YOU HAVE vs WHAT YOU NEED

### **✅ ALREADY HAVE:**
- [x] **Gmail API** - Credentials in `credentials/gmail_credentials.json`
- [x] **LinkedIn API** - Credentials in `credentials/linkedin_config.json`
- [x] **Twitter/X API** - Credentials in `credentials/twitter_config.json`

### **📝 NEED TO GET:**
- [ ] **Facebook/Instagram API** - Follow **FACEBOOK_CREDENTIALS_DETAILED.md**
- [ ] **Odoo (Local)** - Follow **ODOO_CREDENTIALS_DETAILED.md**

---

## 🎯 STEP-BY-STEP ORDER

### **TODAY (1-2 hours):**

#### **1. Facebook/Instagram (30-45 minutes)**

**File to Follow:** `FACEBOOK_CREDENTIALS_DETAILED.md`

**Quick Steps:**
1. Go to https://developers.facebook.com/
2. Login with Facebook
3. Click "My Apps" → "Create App"
4. Select "Business" → "Next"
5. App Name: "AI Employee Social"
6. Copy App ID and App Secret
7. Add Instagram Basic Display product
8. Get Page Access Token from Graph API Explorer
9. Get Page ID
10. Get Instagram Account ID
11. Save to `credentials/facebook_config.json`

**Expected Output:**
```json
{
  "app_id": "123456789012345",
  "app_secret": "a1b2c3d4e5f6...",
  "access_token": "EAAcXyZ...",
  "page_id": "987654321098765",
  "instagram_account_id": "17841405309211844"
}
```

**Test:**
```powershell
cd AI_Employee_Vault/scripts
python facebook_instagram_watcher.py --once
```

**Success Message:**
```
[✓] Connected to Facebook
[✓] Connected to Instagram
```

---

#### **2. Odoo Local Setup (30-45 minutes)**

**File to Follow:** `ODOO_CREDENTIALS_DETAILED.md`

**Quick Steps:**
1. Download Docker Desktop from https://www.docker.com/products/docker-desktop/
2. Install Docker Desktop
3. Start Docker (whale icon in system tray)
4. Run: `docker pull odoo:19.0`
5. Run: `docker run -d -p 8069:8069 --name odoo odoo:19.0`
6. Open http://localhost:8069
7. Create database (name: `odoo_db`)
8. Install "Invoicing" app
9. Create test customer and invoice
10. Save credentials to `credentials/odoo_config.json`

**Expected Output:**
```json
{
  "url": "http://localhost:8069",
  "database": "odoo_db",
  "username": "admin",
  "password": "YourPassword123"
}
```

**Test:**
```powershell
python odoo_integration.py --test-connection
```

**Success Message:**
```
[✓] Connected to Odoo!
User ID: 2
```

---

## 📁 CREDENTIALS FILES LOCATION

**All credentials go in:**
```
C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\credentials\
```

**Files to have:**

| File | Platform | Status |
|------|----------|--------|
| `gmail_credentials.json` | Gmail | ✅ Already Have |
| `linkedin_config.json` | LinkedIn | ✅ Already Have |
| `twitter_config.json` | Twitter/X | ✅ Already Have |
| `facebook_config.json` | Facebook/Instagram | 📝 Get Today |
| `odoo_config.json` | Odoo (Local) | 📝 Get Today |

---

## 🔍 QUICK VERIFICATION

**Check if all credentials exist:**

```powershell
cd credentials
dir *.json
```

**Expected Output:**
```
gmail_credentials.json
linkedin_config.json
twitter_config.json
facebook_config.json
odoo_config.json
```

**Test All Connections:**

```powershell
cd ..\AI_Employee_Vault\scripts

# Test Gmail
python gmail_watcher_enhanced.py --once

# Test LinkedIn
python linkedin_scheduler_enhanced.py --test-connection

# Test Twitter
python twitter_poster.py --test-connection

# Test Facebook/Instagram
python facebook_instagram_watcher.py --once

# Test Odoo
python odoo_integration.py --test-connection
```

**Expected:** All show `[✓] Connected` or similar success messages.

---

## 📚 DETAILED GUIDES

### **For Facebook/Instagram:**

**Read:** `FACEBOOK_CREDENTIALS_DETAILED.md`

**Contains:**
- Step-by-step with visual descriptions
- What you see at each step
- Exact clicks and inputs
- Troubleshooting common errors
- Screenshot descriptions

**Follow if:**
- Never created Facebook app before
- Want visual guidance
- Need troubleshooting help

---

### **For Odoo:**

**Read:** `ODOO_CREDENTIALS_DETAILED.md`

**Contains:**
- Docker installation steps
- Odoo deployment commands
- Database creation walkthrough
- App installation guide
- Test invoice creation
- AI integration testing

**Follow if:**
- Never used Docker before
- Want step-by-step guidance
- Need visual descriptions

---

## 🎯 WHICH GUIDE TO READ?

### **If you're a beginner:**

1. Start with `FACEBOOK_CREDENTIALS_DETAILED.md`
   - Follow every step
   - Don't skip
   - Check off each step

2. Then read `ODOO_CREDENTIALS_DETAILED.md`
   - Install Docker first
   - Then deploy Odoo
   - Test connection

3. Finally, run Gold Tier:
   ```powershell
   python gold_tier_orchestrator.py --start
   ```

### **If you're experienced:**

1. **Facebook/Instagram:**
   - Create app at https://developers.facebook.com/apps
   - Get credentials
   - Save to `credentials/facebook_config.json`
   - Test: `python facebook_instagram_watcher.py --once`

2. **Odoo:**
   - `docker run -d -p 8069:8069 odoo:19.0`
   - Access http://localhost:8069
   - Create database
   - Save to `credentials/odoo_config.json`
   - Test: `python odoo_integration.py --test-connection`

3. **Run Gold Tier:**
   ```powershell
   python gold_tier_orchestrator.py --start
   ```

---

## ✅ FINAL CHECKLIST

**After getting all credentials:**

- [ ] `credentials/gmail_credentials.json` exists and works
- [ ] `credentials/linkedin_config.json` exists and works
- [ ] `credentials/twitter_config.json` exists and works
- [ ] `credentials/facebook_config.json` exists and works
- [ ] `credentials/odoo_config.json` exists and works
- [ ] All test commands pass
- [ ] Gold Tier orchestrator starts successfully

**Run Gold Tier:**
```powershell
cd AI_Employee_Vault/scripts
python gold_tier_orchestrator.py --start
```

**Check Status:**
```powershell
python gold_tier_orchestrator.py --status
```

**Expected Output:**
```
🟢 gmail_watcher: Running
🟢 linkedin_scheduler: Running
🟢 twitter_poster: Running
🟢 facebook_instagram_watcher: Running
🟢 odoo_integration: Running
🟢 ceo_briefing: Scheduled
🟢 error_recovery: Running
🟢 ralph_loop: Running
```

---

## 🐛 TROUBLESHOOTING

### **Problem: Facebook app creation fails**

**Solution:**
- Read: `FACEBOOK_CREDENTIALS_DETAILED.md` Step 2-4
- Ensure you selected "Business" app type
- Verify email address

### **Problem: Instagram not connecting**

**Solution:**
- Read: `FACEBOOK_CREDENTIALS_DETAILED.md` Step 9
- Instagram must be Business/Creator account
- Connect Instagram to Facebook Page first

### **Problem: Docker won't install**

**Solution:**
- Read: `ODOO_CREDENTIALS_DETAILED.md` Troubleshooting section
- Enable WSL 2: `wsl --install`
- Restart computer

### **Problem: Odoo won't start**

**Solution:**
```powershell
# Check if running
docker ps

# If not running
docker start odoo

# Check logs
docker logs odoo
```

### **Problem: Connection test fails**

**Solution:**
1. Check credentials file syntax (valid JSON)
2. Verify all required fields present
3. Ensure no typos in field names
4. Re-generate access tokens if expired

---

## 📊 CREDENTIALS SUMMARY

### **Gmail API** ✅ (Already Have)
- **File:** `gmail_credentials.json`
- **Type:** OAuth 2.0
- **Scope:** Read/send emails
- **Renewal:** Token auto-refreshes

### **LinkedIn API** ✅ (Already Have)
- **File:** `linkedin_config.json`
- **Type:** OAuth 2.0 + Access Token
- **Scope:** Post updates, read profile
- **Renewal:** Manual (every 60 days)

### **Twitter/X API** ✅ (Already Have)
- **File:** `twitter_config.json`
- **Type:** OAuth 1.0a
- **Scope:** Post tweets, read timeline
- **Renewal:** Never (unless revoked)

### **Facebook/Instagram API** 📝 (Get Today)
- **File:** `facebook_config.json`
- **Type:** OAuth 2.0 + Page Token
- **Scope:** Post, read messages, comments
- **Renewal:** Manual (every 60 days)

### **Odoo (Local)** 📝 (Get Today)
- **File:** `odoo_config.json`
- **Type:** JSON-RPC API
- **Scope:** Invoices, customers, accounting
- **Renewal:** Never (local instance)

---

## 🎉 AFTER ALL CREDENTIALS READY

**1. Run Complete Gold Tier:**
```powershell
cd AI_Employee_Vault/scripts
python gold_tier_orchestrator.py --start
```

**2. Monitor Dashboard:**
```powershell
cd ..
type Dashboard.md
```

**3. Check Logs:**
```powershell
type Logs\gold_tier_orchestrator.log
```

**4. Verify Work Getting Done:**
```powershell
dir Needs_Action\*.md
dir Pending_Approval\*.md
dir Done\*.md
```

---

## 📚 ADDITIONAL RESOURCES

**For More Help:**

1. **Understanding Gold Tier:**
   - Read: `GOLD_TIER_EXPLAINED.md`
   - What it does
   - How it works
   - Complete workflows

2. **Testing Guide:**
   - Read: `REAL_TESTING_GUIDE.md`
   - Test each integration
   - Verify functionality

3. **Quick Start:**
   - Read: `START_HERE.md`
   - Roadmap
   - Learning path

---

## 🎯 NEXT STEPS

**Right Now:**

1. **Choose one:**
   - Facebook/Instagram first → Open `FACEBOOK_CREDENTIALS_DETAILED.md`
   - Odoo first → Open `ODOO_CREDENTIALS_DETAILED.md`

2. **Follow step-by-step:**
   - Don't skip steps
   - Check off each step
   - Verify before moving on

3. **Test:**
   - Run test command
   - Verify success message
   - Move to next platform

4. **Run Gold Tier:**
   - All credentials ready
   - Start orchestrator
   - Watch it work!

---

*Complete Credentials Guide*  
*Hackathon 0 - Gold Tier AI Employee*  
*All Platforms - One Document*
