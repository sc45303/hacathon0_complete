# 🔐 Re-authenticate Gmail for Sending Emails

**Problem:** Your current Gmail token only has permission to READ emails, not SEND them.

**Error you saw:**
```
Error: 'invalid_scope: Bad Request'
```

**Solution:** Re-authenticate with full permissions including `gmail.send`

---

## ✅ Step-by-Step: Re-authenticate

### Step 1: Run Authentication Script

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python gmail_authenticate.py
```

### Step 2: Follow Prompts

1. Script will show you the permissions it needs:
   - ✅ Read emails
   - ✅ **Send emails** ← This is the new one!
   - ✅ Create drafts
   - ✅ Modify labels

2. Press **Enter** to continue

3. Browser will open automatically

4. **Sign in** with your Gmail account (sc3078745@gmail.com)

5. You'll see a warning: **"Google hasn't verified this app"**
   - This is NORMAL for personal projects
   - Click **"Continue"** or **"Go to [App Name] (unsafe)"**

6. You'll see the permissions screen:
   - "View your email messages and settings"
   - **"Send email as you"** ← This is what we need!
   
7. Click **"Allow"** or **"Continue"**

8. Browser will show "Authentication complete" or similar

9. Script will save new token with send permissions

### Step 3: Verify Success

Script will show:
```
✅ SUCCESS! Authentication complete!

Your Gmail account now has FULL access including:
  ✅ Read emails
  ✅ Send emails
  ✅ Create drafts
  ✅ Modify labels

Connected to: sc3078745@gmail.com

Ready to send emails! 🎉
```

---

## 🧪 Test Email Sending

After re-authentication, test the complete flow:

### 1. Send yourself an email
- To: sc3078745@gmail.com
- Subject: Test Email Sending
- Body: Please reply to this

### 2. Run Gmail Watcher
```bash
python gmail_watcher.py --once
```

### 3. Edit email file with instructions
```bash
notepad ..\Needs_Action\email\EMAIL_*.md
```

Add:
```markdown
**User Notes Section:**

**ACTION REQUIRED: Send email reply**

Please send this reply:
---
Dear Sender,

Thank you for your email. I confirm receipt.

Best regards,
Suhail Khan
---
```

### 4. Run Auto Executor
```bash
python auto_executor.py --once
```

### 5. Approve the email
```bash
move Pending_Approval\APPROVAL_*.md Approved\
```

### 6. Send email
```bash
python approval_processor.py --once
```

### 7. Check Gmail Sent folder
Email should be there! ✅

---

## 🔧 Troubleshooting

### If authentication fails:

1. **Check credentials file exists:**
   ```bash
   dir ..\credentials\gmail_credentials.json
   ```

2. **Delete old token manually:**
   ```bash
   del ..\credentials\gmail_token.json
   ```

3. **Try again:**
   ```bash
   python gmail_authenticate.py
   ```

### If browser doesn't open:

1. Script will show a URL
2. Copy the URL
3. Paste in your browser manually
4. Complete authentication
5. Copy the authorization code
6. Paste in terminal when prompted

### If you see "Access blocked":

1. Click "Continue" (it's safe - it's your own app!)
2. Or click "Go to [App Name] (unsafe)"
3. This is normal for personal OAuth apps

---

## 📝 What Changed

**Before:**
- Token had scopes: `gmail.readonly`, `gmail.modify`
- Could only READ emails
- Sending failed with "invalid_scope"

**After:**
- Token has scopes: `gmail.send`, `gmail.compose`, `gmail.readonly`, `gmail.modify`
- Can READ emails ✅
- Can SEND emails ✅
- Can CREATE drafts ✅

---

**Next:** Run `python gmail_authenticate.py` to re-authenticate! 🚀
