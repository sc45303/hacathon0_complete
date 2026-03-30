# ⚠️ FACEBOOK TOKEN EXPIRED - AGAIN!

**Your Facebook Page Access Token has expired (again).**

---

## 🔍 WHAT HAPPENED?

```
Token expired at: 9:00 AM PDT
Current time: 9:09 AM PDT
Error: Session has expired
```

**Facebook Page Access Tokens expire after ~24 hours** (sometimes less).

---

## ✅ SOLUTION: GET FRESH TOKEN (5 MINUTES)

### Step 1: Go to Graph API Explorer
**URL:** https://developers.facebook.com/tools/explorer/

### Step 2: Select Your App
- Click dropdown at top
- Select **"Ai Employee"** (App ID: 1265187842376125)

### Step 3: IMPORTANT - Change to Page Token
- At the top, you'll see **"User Token"** button
- **CLICK IT** and change to **"Page Token"** ← THIS IS CRITICAL!
- Select your page: **"AIEmployee"** (Page ID: 999949029872562)

### Step 4: Grant Permissions
Make sure these are checked:
- ✅ `pages_messaging`
- ✅ `pages_read_engagement`
- ✅ `pages_manage_posts`
- ✅ `pages_read_user_content`

### Step 5: Copy the Token
- A very long string will appear in "Access Token" field
- **Copy the ENTIRE token** (it's 200+ characters)
- It should start with: `EAANZAMbuZBZBa...`

### Step 6: Update Config File
1. Open: `AI_Employee_Vault/credentials/facebook_config.json`
2. Replace the `access_token` value with your new token
3. **Save the file**

### Step 7: Test It
```powershell
cd AI_Employee_Vault\scripts
python facebook_workflow_test.py
```

**Expected:**
```
✅ STEP 1: Getting recent Facebook messages...
✅ Found X conversation(s)
✅ STEP 5: Sending Reply via Facebook API...
✅✅✅ SUCCESS! REPLY SENT! ✅✅✅
```

---

## 🎯 FOR YOUR DEMO

**BEFORE recording your demo:**

1. ✅ Get fresh Facebook token (follow steps above)
2. ✅ Update `facebook_config.json`
3. ✅ Test with: `python facebook_workflow_test.py`
4. ✅ Verify it says "SUCCESS! REPLY SENT!"
5. ✅ Check your Facebook Page inbox to see the reply
6. ✅ THEN record your demo video

---

## ⏰ TOKEN LIFESPAN

| Token Type | Lifespan | What Happens |
|------------|----------|--------------|
| **User Token** | 1-4 hours | Expires quickly ❌ |
| **Page Token** | 24-60 days | What you need ✅ |

**You MUST use Page Token, not User Token!**

**How to tell:**
- **Page Token:** Very long (200+ chars), starts with `EAANZAMbuZBZBa...`
- **User Token:** Shorter (< 200 chars), expires in hours

---

## 🚀 QUICK TEST COMMAND

After getting new token, run this:

```powershell
python facebook_workflow_test.py
```

This will:
1. ✅ Get recent messages
2. ✅ Create action file
3. ✅ Create approval request
4. ✅ Send reply via Facebook API
5. ✅ Show you the result
6. ✅ Move to Done folder

**Then check your Facebook Page inbox to see the reply!**

---

## 💡 PRO TIP: TOKEN MANAGEMENT

**For production use, you need to:**

1. **Get Long-Lived Page Token** (60 days)
   - Exchange short-lived token for long-lived
   - Use Facebook's token exchange endpoint

2. **Set Up Token Refresh**
   - Script to auto-refresh before expiry
   - Store new token automatically

3. **Monitor Token Expiry**
   - Check token validity before each use
   - Alert when about to expire

**For hackathon demo:**
- Just get fresh token before recording
- Takes 5 minutes
- Works perfectly for demo

---

## 📝 TOKEN REFRESH CHECKLIST

Before each demo/test session:

- [ ] Go to Graph API Explorer
- [ ] Select "Ai Employee" app
- [ ] Change to "Page Token" (NOT User Token!)
- [ ] Select "AIEmployee" page
- [ ] Copy the long token
- [ ] Update `facebook_config.json`
- [ ] Run `python facebook_workflow_test.py`
- [ ] Verify "SUCCESS! REPLY SENT!"
- [ ] Check Facebook inbox for reply

**Takes 5 minutes, ensures everything works!**

---

## 🎬 DEMO DAY PROCEDURE

**On demo day, do this 15 minutes before recording:**

1. Get fresh Facebook token (5 min)
2. Update config file (1 min)
3. Test workflow (3 min)
4. Verify reply sent to Facebook (2 min)
5. Start recording demo (4 min)

**Total: 15 minutes prep for perfect demo!**

---

## ✅ SUMMARY

**Problem:** Token expires every 24-60 days  
**Solution:** Get fresh token from Graph API Explorer  
**Time:** 5 minutes  
**Frequency:** Before each demo/test session  

**For production:** Implement auto-refresh (post-hackathon)  
**For demo:** Manual refresh works perfectly!

---

**Ready to test? Run:**
```powershell
python facebook_workflow_test.py
```

**Then check your Facebook Page inbox!** 📬
