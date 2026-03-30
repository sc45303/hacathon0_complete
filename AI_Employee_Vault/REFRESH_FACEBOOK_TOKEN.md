# 🔄 HOW TO REFRESH FACEBOOK TOKEN

**Your Facebook Page Access Token has expired. Here's how to get a new one.**

---

## ⚡ QUICK STEPS (5 minutes)

### Step 1: Go to Graph API Explorer

Open: https://developers.facebook.com/tools/explorer/

### Step 2: Select Your App

1. Click the dropdown at the top
2. Select **"Ai Employee"** (App ID: 1265187842376125)
3. If not listed, create a new app or select any app

### Step 3: Generate Page Access Token

1. Click **"Generate Access Token"** button
2. **IMPORTANT:** At the top, change from **"User Token"** to **"Page Token"**
3. Select your page: **"AIEmployee"** (Page ID: 999949029872562)
4. Grant permissions:
   - ✅ `pages_messaging`
   - ✅ `pages_read_engagement`
   - ✅ `pages_manage_posts`
   - ✅ `pages_read_user_content`

### Step 4: Copy the Token

1. A long token will appear in the "Access Token" field
2. **Copy the entire token** (it's very long)
3. **IMPORTANT:** This is a **Page Access Token**, not User Token!

### Step 5: Update Config File

1. Open: `AI_Employee_Vault/credentials/facebook_config.json`
2. Replace the `access_token` value with your new token
3. Save the file

### Step 6: Test It

```powershell
cd AI_Employee_Vault\scripts
python facebook_instagram_watcher.py --once
```

**Expected Output:**
```
✅ Loaded Facebook/Instagram credentials
✅ Authenticated with Facebook Page: 999949029872562
✅ Retrieved X new Facebook messages
```

---

## 📝 EXAMPLE CONFIG FILE

```json
{
  "app_id": "1265187842376125",
  "app_secret": "06358e7339cfccfdfeef28ae8c4fa657",
  "access_token": "EAANZAMbuZBZBa4BQyz6hbeRZAwE8J7Xz2ZAM84T2uSbMxBn3XVOXkkI7JSeUhtIZBYjJ3mWsunKZBW1dRQaKWySGmluj3aaeQcZBXMTTriU7fz1JKMrqXPGHZAqNYAlA7FwBtkoee4WCHdcMMTAtgyal4Iw70kXN1LInTuYASG2ZAYxGcrvet8wypdZBRl6EtNjffTqU4Gf1YiMRsTxNeEGpfJtzdHyirfrjmLXIheOuvgZD",
  "page_id": "999949029872562",
  "instagram_account_id": "44821788131"
}
```

Replace the `access_token` value with your new token.

---

## ⚠️ IMPORTANT NOTES

### Token Expiry

- **Page Access Tokens** last ~60 days
- **User Access Tokens** last only a few hours
- **You must use Page Access Token** for the watcher to work!

### How to Tell if It's Page Token?

Page tokens usually start with: `EAANZAMbuZBZBa...`

If your token is short (< 100 chars), it's probably a User Token ❌

### Token Expired During Demo?

**Quick fix:**
1. Go to Graph API Explorer
2. Generate new Page Token
3. Update config file
4. Run watcher again

Takes 2 minutes!

---

## 🎯 FOR HACKATHON DEMO

**Before recording your demo:**

1. ✅ Get fresh Page Access Token
2. ✅ Update `facebook_config.json`
3. ✅ Run `facebook_instagram_watcher.py --once` to test
4. ✅ Verify it shows "Authenticated with Facebook Page"
5. ✅ THEN record your demo video

**This ensures Facebook integration works LIVE during demo!**

---

## 🔧 TROUBLESHOOTING

### "Invalid App ID"

Make sure you're using the correct App ID: **1265187842376125**

### "Page Not Found"

Make sure you're selecting the correct Page: **AIEmployee** (999949029872562)

### "Token Expired"

Generate a new Page Access Token (follow steps above)

### "0 Messages"

This is normal if no new messages in last 60 minutes. The authentication working is what matters for the demo!

---

## ✅ VERIFICATION CHECKLIST

After updating token:

- [ ] Token is very long (> 200 characters)
- [ ] Token starts with `EAANZAMbuZBZBa`
- [ ] Config file saved
- [ ] `facebook_instagram_watcher.py --once` runs without token errors
- [ ] Shows "Authenticated with Facebook Page: 999949029872562"

---

**Ready for demo! 🚀**

*Last Updated: 2026-03-28*
