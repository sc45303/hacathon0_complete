# 📘 FACEBOOK/INSTAGRAM CREDENTIALS - ULTRA DETAILED GUIDE

**Step-by-Step with Screenshots Description**

---

## ✅ WHAT YOU ALREADY HAVE

- [x] Gmail credentials ✅
- [x] LinkedIn credentials ✅
- [x] Twitter/X credentials ✅
- [ ] **Facebook/Instagram** ← **We're doing this now**
- [ ] Odoo (local, no API needed)

---

## 🎯 STEP-BY-STEP: FACEBOOK/INSTAGRAM CREDENTIALS

### **STEP 1: Go to Facebook Developers**

**Action:**
1. Open browser
2. Go to: **https://developers.facebook.com/**
3. Click "Get Started" or "Log In" (top right)
4. Login with your Facebook account

**What You Should See:**
```
┌─────────────────────────────────────────────────────┐
│  Facebook Developers                                │
│                                                     │
│  [Search]              [Docs] [Community] [Login]  │
│                                                     │
│  Build your next app with Facebook                │
│                                                     │
│  [Get Started] [Learn More]                        │
└─────────────────────────────────────────────────────┘
```

**After Login:**
```
┌─────────────────────────────────────────────────────┐
│  Facebook Developers                    [Your Name]▼│
│                                                     │
│  [Search]              [Docs] [Community]           │
│                                                     │
│  My Apps                                            │
│  ┌──────────────────────────────────────────────┐  │
│  │  You don't have any apps yet                 │  │
│  │                                              │  │
│  │  [Create App] ← CLICK THIS                   │  │
│  └──────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

---

### **STEP 2: Create Your First App**

**Action:**
1. Click **"Create App"** button
2. A popup window appears

**What You Should See (Popup):**
```
┌─────────────────────────────────────────────────────┐
│  Select App Type                                    │
│                                                     │
│  ○ Consumer     - For apps that use Facebook Login  │
│  ○ Business     - For businesses and developers     │
│  ○ Experience   - For AR/VR experiences             │
│                                                     │
│  [Next]                                             │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. Select **"Business"** (second option)
2. Click **"Next"**

**Why Business?**
- You need business features for Pages and Instagram
- Allows posting and managing content
- Required for API access

---

### **STEP 3: Fill App Information**

**What You Should See:**
```
┌─────────────────────────────────────────────────────┐
│  App Details                                       │
│                                                     │
│  App Name:                                         │
│  ┌──────────────────────────────────────────────┐  │
│  │ AI Employee Social                          │  │ ← TYPE THIS
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  App Contact Email:                                │
│  ┌──────────────────────────────────────────────┐  │
│  │ your-email@gmail.com                        │  │ ← YOUR EMAIL
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  [Create App] ← CLICK                              │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. **App Name:** Type `AI Employee Social` (or any name you want)
2. **Contact Email:** Enter your email
3. Click **"Create App"**

**Security Check (May Appear):**
```
┌─────────────────────────────────────────────────────┐
│  Security Check                                     │
│                                                     │
│  Please enter your password to continue:           │
│  ┌──────────────────────────────────────────────┐  │
│  │ ●●●●●●●●●●                                  │  │
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  [Confirm]                                         │
└─────────────────────────────────────────────────────┘
```

**Action:** Enter your Facebook password and click Confirm

---

### **STEP 4: App Dashboard Appears**

**What You Should See (Success!):**
```
┌─────────────────────────────────────────────────────┐
│  AI Employee Social                         [Settings]│
│  App ID: 123456789012345                            │
│                                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │  Add Products to Your App                    │  │
│  │                                              │  │
│  │  [Instagram Basic Display] [Set Up]         │  │ ← WE NEED THIS
│  │  [Facebook Login]          [Set Up]         │  │
│  │  [Graph API]               [Set Up]         │  │
│  │                                              │  │
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  Getting Started                                    │
│  1. Add products                                   │
│  2. Configure settings                             │
│  3. Submit for review                              │
└─────────────────────────────────────────────────────┘
```

**✅ YOU DID IT!** App is created!

**Note the App ID:** `123456789012345` (yours will be different number)

---

### **STEP 5: Add Instagram Basic Display**

**Action:**
1. Scroll to "Add Products to Your App" section
2. Find **"Instagram Basic Display"**
3. Click **"Set Up"** button next to it

**What You Should See After Clicking:**
```
┌─────────────────────────────────────────────────────┐
│  Instagram Basic Display                    [Settings]│
│                                                     │
│  Instagram Basic Display API                       │
│                                                     │
│  Client OAuth Settings                             │
│  ┌──────────────────────────────────────────────┐  │
│  │  Valid OAuth Redirect URIs                   │  │
│  │  ┌────────────────────────────────────────┐  │  │
│  │  │ https://localhost:8080/callback       │  │  │ ← ADD THIS
│  │  └────────────────────────────────────────┘  │  │
│  │                                              │  │
│  │  [Add Platform]                              │  │
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  App Review                                        │
│  Status: Not Submitted                             │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. In "Valid OAuth Redirect URIs" field
2. Type: `https://localhost:8080/callback`
3. Click **"Save Changes"** (bottom of page)

**What You Should See After Save:**
```
✓ Changes saved successfully
```

---

### **STEP 6: Get App Secret**

**Action:**
1. In left sidebar, click **"Settings"** → **"Basic"**
2. Page loads with app details

**What You Should See:**
```
┌─────────────────────────────────────────────────────┐
│  App Settings - Basic                              │
│                                                     │
│  App ID:                                           │
│  ┌──────────────────────────────────────────────┐  │
│  │ 123456789012345 (read-only)                 │  │ ← COPY THIS
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  App Secret:                                       │
│  ┌──────────────────────────────────────────────┐  │
│  │ a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6           │  │ ← CLICK "SHOW"
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  App Domain:                                       │
│  ┌──────────────────────────────────────────────┐  │
│  │ (optional)                                  │  │
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  [Save Changes]                                    │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. Click **"Show"** button next to App Secret
2. Enter password if prompted
3. **Copy App ID** (example: `123456789012345`)
4. **Copy App Secret** (example: `a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6`)

**✅ SAVE THESE!** You need them for credentials file.

---

### **STEP 7: Get Page Access Token**

**Action:**
1. Open new browser tab
2. Go to: **https://developers.facebook.com/tools/explorer/**

**What You Should See:**
```
┌─────────────────────────────────────────────────────┐
│  Graph API Explorer                                │
│                                                     │
│  Application:                                      │
│  ┌──────────────────────────────────────────────┐  │
│  │ AI Employee Social ▼                       │  │ ← SELECT YOUR APP
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  Access Token:                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │ EAA... (long string)                        │  │ ← WILL APPEAR
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  [Get Token] [Submit]                              │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. Make sure your app "AI Employee Social" is selected
2. Click **"Get Token"** button
3. Click **"Get Page Access Token"**

**Popup Appears:**
```
┌─────────────────────────────────────────────────────┐
│  Select Page                                       │
│                                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │ ○ Your Page Name 1                          │  │
│  │ ○ Your Page Name 2                          │  │
│  │ ○ Create New Page                           │  │
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  [Generate Access Token]                           │
└─────────────────────────────────────────────────────┘
```

**If You Don't Have a Page:**
- Click "Create New Page"
- Follow Facebook's page creation process
- Come back to this step

**Action:**
1. Select your Facebook Page (click on it)
2. Click **"Generate Access Token"**

**Permissions Popup:**
```
┌─────────────────────────────────────────────────────┐
│  Permissions Request                               │
│                                                     │
│  AI Employee Social wants to:                      │
│  ☑ Manage your Pages                               │
│  ☑ Read your Page content                          │
│  ☑ Access Instagram account                        │
│                                                     │
│  [Continue] [Cancel]                               │
└─────────────────────────────────────────────────────┘
```

**Action:** Click **"Continue"**

**What You Should See:**
```
┌─────────────────────────────────────────────────────┐
│  Graph API Explorer                                │
│                                                     │
│  Access Token:                                     │
│  ┌──────────────────────────────────────────────┐  │
│  │ EAAcXyZ1234567890abcdefg... (very long)     │  │ ← COPY THIS!
│  └──────────────────────────────────────────────┘  │
│                                                     │
│  [Copy]                                            │
└─────────────────────────────────────────────────────┘
```

**Action:**
1. Click **"Copy"** button
2. **SAVE THIS TOKEN!** This is your Page Access Token

---

### **STEP 8: Get Your Page ID**

**Action:**
1. In Graph API Explorer, you should still see the token
2. In the text box below, type:
```
me?fields=accounts{id,name}
```
3. Click **"Submit"** button

**What You Should See (Response):**
```json
{
  "accounts": {
    "data": [
      {
        "id": "987654321098765",
        "name": "Your Page Name"
      }
    ]
  }
}
```

**Action:**
1. **Copy the "id" value** (example: `987654321098765`)
2. This is your **Page ID**

---

### **STEP 9: Get Instagram Account ID**

**Action:**
1. In Graph API Explorer, clear the previous query
2. Type this in the box:
```
me?fields=instagram_business_account{id,username}
```
3. Click **"Submit"**

**What You Should See (Response):**
```json
{
  "instagram_business_account": {
    "id": "17841405309211844",
    "username": "your_instagram_handle"
  }
}
```

**If You See Error:**
```
{
  "error": {
    "message": "Unsupported get_request",
    "type": "GraphMethodException"
  }
}
```

**This means:** Your Instagram account is not connected to your Facebook Page.

**Fix It:**
1. Go to your Facebook Page
2. Click "Settings"
3. Click "Instagram"
4. Click "Connect Account"
5. Login to Instagram
6. Come back to Graph API Explorer
7. Try the query again

**Action:**
1. **Copy the "id" value** (example: `17841405309211844`)
2. This is your **Instagram Account ID**

---

### **STEP 10: Create Credentials File**

**Action:**
1. Open Notepad or any text editor
2. Copy this template:

```json
{
  "app_id": "YOUR_APP_ID_HERE",
  "app_secret": "YOUR_APP_SECRET_HERE",
  "access_token": "YOUR_ACCESS_TOKEN_HERE",
  "page_id": "YOUR_PAGE_ID_HERE",
  "instagram_account_id": "YOUR_IG_ACCOUNT_ID_HERE"
}
```

3. Replace with YOUR values:

**Example (with fake data):**
```json
{
  "app_id": "123456789012345",
  "app_secret": "a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6",
  "access_token": "EAAcXyZ1234567890abcdefghijklmnopqrstuvwxyz",
  "page_id": "987654321098765",
  "instagram_account_id": "17841405309211844"
}
```

4. Save the file as: `credentials/facebook_config.json`

**Full Path:**
```
C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\credentials\facebook_config.json
```

---

### **STEP 11: Verify Your Credentials File**

**Action:**
1. Open File Explorer
2. Navigate to: `credentials\` folder
3. Check if `facebook_config.json` exists
4. Right-click → Open with → Notepad

**What You Should See:**
```json
{
  "app_id": "123456789012345",
  "app_secret": "a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6",
  "access_token": "EAAcXyZ1234567890abcdefghijklmnopqrstuvwxyz",
  "page_id": "987654321098765",
  "instagram_account_id": "17841405309211844"
}
```

**✅ CHECKLIST:**
- [ ] File exists at correct location
- [ ] All 5 fields present (app_id, app_secret, access_token, page_id, instagram_account_id)
- [ ] No typos in field names
- [ ] Values are your actual credentials (not placeholders)
- [ ] File is valid JSON (no syntax errors)

---

### **STEP 12: Test Connection**

**Action:**
1. Open PowerShell or Command Prompt
2. Navigate to scripts folder:

```powershell
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
```

3. Run test command:

```powershell
python facebook_instagram_watcher.py --once
```

**What You Should See (Success):**
```
Facebook/Instagram Watcher - Single Run
============================================================
[✓] Connected to Facebook
[✓] Page: Your Page Name (987654321098765)
[✓] Connected to Instagram
[✓] Account: your_instagram_handle (17841405309211844)
[✓] No new messages or comments
[✓] Watcher completed successfully
============================================================
```

**What You Might See (Errors):**

**Error 1: Invalid Access Token**
```
[✗] Error: Invalid OAuth access token
```
**Fix:** Go back to Step 7, generate new access token

**Error 2: Instagram Not Connected**
```
[✗] Error: Instagram account not found
```
**Fix:** Go to Step 9, connect Instagram to Facebook Page

**Error 3: File Not Found**
```
[✗] Error: credentials/facebook_config.json not found
```
**Fix:** Check file path in Step 10, ensure file exists

---

## 📋 SUMMARY OF ALL CREDENTIALS

**You Should Now Have:**

| Credential | Value | Where Found |
|------------|-------|-------------|
| `app_id` | `123456789012345` | Step 6 - App Dashboard |
| `app_secret` | `a1b2c3d4...` | Step 6 - Click "Show" |
| `access_token` | `EAAcXyZ...` | Step 7 - Graph API Explorer |
| `page_id` | `987654321098765` | Step 8 - Graph API Query |
| `instagram_account_id` | `17841405309211844` | Step 9 - Graph API Query |

**All saved in:** `credentials/facebook_config.json`

---

## 🎯 WHAT YOU CAN DO NOW

**With Facebook/Instagram credentials:**

1. **Monitor Messages:**
   - AI watches for new messages on Facebook Page
   - Creates action files when messages arrive
   - Suggests reply drafts

2. **Monitor Comments:**
   - AI watches for comments on posts
   - Creates action files for engagement
   - Suggests responses

3. **Monitor Instagram:**
   - AI watches for Instagram comments
   - Tracks mentions
   - Monitors engagement

4. **Post to Facebook:**
   - AI creates post drafts
   - You approve in Pending_Approval/
   - AI publishes to your Page

5. **Post to Instagram:**
   - AI creates post drafts
   - You approve
   - AI publishes to Instagram

---

## ✅ VERIFICATION CHECKLIST

**Did You Complete Everything?**

- [ ] Created Facebook Developer account
- [ ] Created Business App
- [ ] Added Instagram Basic Display product
- [ ] Set OAuth redirect URI
- [ ] Copied App ID
- [ ] Copied App Secret
- [ ] Generated Page Access Token
- [ ] Copied Page ID
- [ ] Connected Instagram to Facebook Page
- [ ] Copied Instagram Account ID
- [ ] Created `credentials/facebook_config.json`
- [ ] All 5 fields filled with real values
- [ ] Test command ran successfully

**If all checked:** 🎉 **FACEBOOK/INSTAGRAM COMPLETE!**

---

## 🐛 TROUBLESHOOTING

### **Problem: Can't find "Create App" button**

**Solution:**
1. Make sure you're logged in
2. Go directly to: https://developers.facebook.com/apps
3. Click "Create App" in top right

### **Problem: No Facebook Pages available**

**Solution:**
1. Go to facebook.com/pages/create
2. Create a new Page
3. Fill in Page name, category
4. Come back to Step 7

### **Problem: Instagram not connecting**

**Solution:**
1. Instagram must be **Business** or **Creator** account
2. Go to Instagram app → Settings → Account
3. Switch to Professional Account
4. Connect to Facebook Page
5. Try Step 9 again

### **Problem: Access Token expires quickly**

**Normal Behavior:**
- Short-lived tokens expire in 1-2 hours
- For testing, this is fine
- For production, you need long-lived tokens (60 days)

**Get Long-Lived Token:**
1. Go to: https://developers.facebook.com/tools/access_token/
2. Select your app
3. Click "Extend Access Token"
4. Copy new token
5. Update `credentials/facebook_config.json`

### **Problem: "Permissions not approved"**

**For Testing (Development Mode):**
- You can use your own Page/Instagram without review
- Other users can't use the app until approved

**For Production:**
1. Go to App Dashboard
2. Click "App Review"
3. Submit for review
4. Wait for Facebook approval (few days)

---

## 🎉 YOU'RE DONE!

**Facebook/Instagram credentials obtained!**

**Next Steps:**
1. ✅ Test with: `python facebook_instagram_watcher.py --once`
2. ✅ Check logs for successful connection
3. ✅ Move to Odoo setup (next guide)

---

*Facebook/Instagram Ultra-Detailed Guide*  
*Hackathon 0 - Gold Tier AI Employee*  
*Step-by-Step with Visual Descriptions*
