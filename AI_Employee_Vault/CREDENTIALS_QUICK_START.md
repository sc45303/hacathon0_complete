# 🚀 START HERE - CREDENTIALS SETUP

**Pick What You Need and Follow Step-by-Step**

---

## ✅ WHAT YOU ALREADY HAVE

- ✅ **Gmail** - Ready
- ✅ **LinkedIn** - Ready  
- ✅ **Twitter/X** - Ready

---

## 📝 WHAT YOU NEED TO GET

### **Option 1: Facebook/Instagram Credentials** ⭐ **DO THIS FIRST**

**Time:** 30-45 minutes

**Detailed Guide:** [`FACEBOOK_CREDENTIALS_DETAILED.md`](FACEBOOK_CREDENTIALS_DETAILED.md)

**Quick Steps:**
1. Go to: https://developers.facebook.com/
2. Login → Create App → Business
3. Get App ID + Secret
4. Add Instagram Basic Display
5. Get Page Access Token
6. Get Page ID + Instagram ID
7. Save to `credentials/facebook_config.json`

**Test:**
```powershell
cd AI_Employee_Vault/scripts
python facebook_instagram_watcher.py --once
```

---

### **Option 2: Odoo (Local Accounting)** ⭐ **DO THIS SECOND**

**Time:** 30-45 minutes

**Detailed Guide:** [`ODOO_CREDENTIALS_DETAILED.md`](ODOO_CREDENTIALS_DETAILED.md)

**Quick Steps:**
1. Install Docker Desktop
2. Run: `docker run -d -p 8069:8069 --name odoo odoo:19.0`
3. Open http://localhost:8069
4. Create database + Install Invoicing
5. Save to `credentials/odoo_config.json`

**Test:**
```powershell
python odoo_integration.py --test-connection
```

---

## 📚 ALL GUIDES

| Guide | What It Covers | Read |
|-------|---------------|------|
| **FACEBOOK_CREDENTIALS_DETAILED.md** | Facebook/Instagram step-by-step | 30 min |
| **ODOO_CREDENTIALS_DETAILED.md** | Odoo setup step-by-step | 30 min |
| **CREDENTIALS_COMPLETE_GUIDE.md** | All credentials in one place | Reference |
| **START_HERE.md** | Gold Tier roadmap | 10 min |
| **GOLD_TIER_EXPLAINED.md** | How Gold Tier works | 30 min |
| **REAL_TESTING_GUIDE.md** | Test everything | 20 min |

---

## 🎯 YOUR ACTION PLAN

### **Today:**

**Morning (30-45 min):**
1. Open `FACEBOOK_CREDENTIALS_DETAILED.md`
2. Follow every step
3. Create `credentials/facebook_config.json`
4. Test connection

**Afternoon (30-45 min):**
1. Open `ODOO_CREDENTIALS_DETAILED.md`
2. Install Docker
3. Deploy Odoo
4. Create `credentials/odoo_config.json`
5. Test connection

**Evening (10 min):**
1. Test all credentials:
   ```powershell
   cd AI_Employee_Vault/scripts
   python facebook_instagram_watcher.py --once
   python odoo_integration.py --test-connection
   ```
2. Run Gold Tier:
   ```powershell
   python gold_tier_orchestrator.py --start
   ```

---

## ✅ VERIFICATION

**After completing both:**

```powershell
cd credentials
dir *.json
```

**Should see:**
- facebook_config.json ✅
- odoo_config.json ✅
- gmail_credentials.json ✅
- linkedin_config.json ✅
- twitter_config.json ✅

**All 5 platforms ready!** 🎉

---

## 🆘 NEED HELP?

**Stuck on Facebook?**
→ Read `FACEBOOK_CREDENTIALS_DETAILED.md` - has visual descriptions

**Stuck on Odoo?**
→ Read `ODOO_CREDENTIALS_DETAILED.md` - has screenshots description

**General Issues?**
→ Read `CREDENTIALS_COMPLETE_GUIDE.md` - troubleshooting section

---

## 🎉 AFTER CREDENTIALS READY

**Run Gold Tier:**
```powershell
cd AI_Employee_Vault/scripts
python gold_tier_orchestrator.py --start
```

**Your AI Employee now:**
- ✅ Monitors Gmail
- ✅ Posts to LinkedIn
- ✅ Posts to Twitter/X
- ✅ Monitors Facebook/Instagram
- ✅ Creates invoices in Odoo
- ✅ Generates CEO Briefings
- ✅ Recovers from errors
- ✅ Never gives up (Ralph Wiggum Loop)

**10/10 Gold Tier Features ACTIVE!** 🚀

---

*Credentials Quick Start*  
*Hackathon 0 - Gold Tier AI Employee*  
*Get Started in 1-2 Hours*
