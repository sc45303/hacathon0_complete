# 🎥 DEMO VIDEO RECORDING GUIDE

**Hackathon 0 Submission - Silver Tier**  
**Duration:** 5-10 minutes

---

## 📋 VIDEO OUTLINE

### **Segment 1: Introduction (30 seconds)**

**Show:** Title screen with project name

**Say:**
"Hi, I'm presenting my Silver Tier AI Employee for Hackathon 0. This autonomous agent manages emails and social media 24/7 with human-in-the-loop approval workflow."

**Show on screen:**

- Project name
- Your name
- Tier: Silver

---

### **Segment 2: Gmail Watcher Demo (1.5 minutes)**

**Show:** Terminal running Gmail watcher diagnostic

**Commands:**

```bash
cd AI_Employee_Vault/scripts
python gmail_watcher_enhanced.py --diagnostic
```

**Say:**
"First, let me show you the enhanced Gmail watcher. It monitors my inbox every 2 minutes and creates detailed action files with AI suggestions."

**Show results:**

```
Found 10 new emails
Created: EMAIL_*.md (10 files)
```

**Open one email file and show:**

- Email content
- AI suggestions (priority, category)
- User options (AUTO_REPLY, MANUAL_REPLY, CUSTOM_REPLY)
- AI-suggested reply

**Say:**
"Each email file includes AI analysis, suggested replies, and three response options for the user to select."

---

### **Segment 3: Email Sending Demo (2 minutes)**

**Show:** Qwen CLI command

**Commands:**

```bash
python qwen_employee.py "Send email to your-email@gmail.com about Demo Test with message This email demonstrates the AI Employee workflow"
```

**Say:**
"Now I'll send an email using Qwen CLI. Watch the complete workflow."

**Show workflow:**

1. ✅ Task created in Inbox/
2. ✅ Qwen processes (run `python qwen_reasoning_loop.py --run-once`)
3. ✅ Plan created in Plans/
4. ✅ Draft created in Pending_Approval/
5. ✅ Show draft with correct to/subject fields

**Say:**
"Qwen created a plan and email draft. Now I need to approve it."

**Approve and send:**

```bash
# Move to Approved
move Pending_Approval\EMAIL_DRAFT_*.md Approved\

# Run approval processor
python approval_workflow.py --run-once
```

**Show result:**

```
[GMAIL] Email sent to your-email@gmail.com
[GMAIL] Message ID: <show-message-id>
```

**Say:**
"Email sent successfully via Gmail API! Let me verify in Gmail."

**Open Gmail Sent folder and show email**

---

### **Segment 4: LinkedIn Posting Demo (2 minutes)**

**Show:** Create manual LinkedIn post

**Commands:**

```bash
python linkedin_scheduler_enhanced.py --manual "🚀 Demo: AI Employee Silver Tier! Automated email and social media management with human approval. #AI #Automation #Hackathon"
```

**Say:**
"Now let's post to LinkedIn. I'll create a manual post for immediate publishing."

**Show workflow:**

1. ✅ Post created in LinkedIn/Manual/
2. ✅ Move to Pending_Approval/
3. ✅ Show post content

**Approve and post:**

```bash
# Move for processing
move LinkedIn\Manual\*.md Pending_Approval\

# Qwen processes
python qwen_reasoning_loop.py --run-once

# Approve
move Pending_Approval\*.md Approved\

# Post
python approval_workflow.py --run-once
```

**Show result:**

```
[LINKEDIN] Posted: https://www.linkedin.com/feed/update/urn:li:share:XXXXXXXXX
```

**Say:**

> "Post published! Let me verify on LinkedIn."

**Open LinkedIn and show live post**

---

### **Segment 5: Silver Tier Features (2 minutes)**

**Show:** `SILVER_TIER_COMPLETE.md` file

**Say:**

> "Let me walk through all 8 Silver Tier requirements and how they're met."

**Show checklist:**

1. ✅ **All Bronze Requirements**
   - Show: Dashboard.md, Company_Handbook.md
   - Show: Folder structure

2. ✅ **Two or More Watchers**
   - Show: gmail_watcher_enhanced.py
   - Show: linkedin_scheduler_enhanced.py

3. ✅ **LinkedIn Auto-Posting**
   - Show: LinkedIn/Scheduled/ folder
   - Show: LinkedIn/Manual/ folder
   - Show: LinkedIn/Posted/ folder

4. ✅ **Qwen Reasoning Loop**
   - Show: Plans/ folder with Plan.md files
   - Show: Execution steps in plan

5. ✅ **MCP Servers**
   - Show: Email sent via Gmail API
   - Show: LinkedIn post via LinkedIn API

6. ✅ **Approval Workflow**
   - Show: Pending_Approval/ folder
   - Show: Approved/ folder
   - Show: Human-in-the-loop process

7. ✅ **Scheduling**
   - Show: enhanced_silver_tier_automation.py
   - Show: Continuous running components

8. ✅ **Agent Skills**
   - Show: qwen_skill_registry.py
   - Show: Skills list (file management, communication, business logic)

---

### **Segment 6: Architecture Overview (1 minute)**

**Show:** README.md architecture section

**Say:**

> "The architecture follows a 3-layer design: Watchers → Qwen Reasoning → Actions, with human approval at every critical step."

**Show diagram:**

```
Watchers (Gmail, LinkedIn)
    ↓
Qwen Reasoning (creates Plan.md)
    ↓
Pending_Approval (human reviews)
    ↓
Approved (human approves)
    ↓
Actions (Gmail API, LinkedIn API)
    ↓
Logs (audit trail)
```

---

### **Segment 7: Audit Trail (30 seconds)**

**Show:** Logs folder

**Commands:**

```bash
dir Logs\*.jsonl
type Logs\2026-03-09.jsonl | findstr "email_sent"
```

**Say:**

> "Every action is logged with timestamp, actor, parameters, and result. This ensures complete transparency and auditability."

**Show log entry:**

```json
{
  "timestamp": "2026-03-09T23:12:28Z",
  "action_type": "email_sent",
  "target": "your-email@gmail.com",
  "result": "success"
}
```

---

### **Segment 8: Conclusion (30 seconds)**

**Show:** Dashboard.md

**Say:**

> "In summary, my Silver Tier AI Employee:
>
> - ✅ Monitors Gmail and LinkedIn 24/7
> - ✅ Sends emails and posts to LinkedIn via official APIs
> - ✅ Requires human approval for all actions
> - ✅ Maintains complete audit trail
> - ✅ Implements all 8 Silver Tier requirements
>
> All features are tested and working with real email sending and LinkedIn posting. Thank you!"

**Show final screen:**

- Project name
- Tier: Silver
- Status: ✅ Complete
- GitHub repo URL
- Contact info

---

## 🎬 RECORDING TIPS

### **Before Recording:**

1. ✅ **Clean up desktop** - Remove distractions
2. ✅ **Close unnecessary apps** - Only terminal, browser, Obsidian
3. ✅ **Set font size** - Large enough to read (16-18pt)
4. ✅ **Test audio** - Clear microphone
5. ✅ **Lighting** - Well-lit room (if showing face)

### **During Recording:**

1. ✅ **Speak clearly** - Slow and confident
2. ✅ **Pause between segments** - Easy editing
3. ✅ **Show, don't tell** - Demonstrate features
4. ✅ **Keep mouse steady** - Smooth movements
5. ✅ **Stay on time** - 5-10 minutes total

### **After Recording:**

1. ✅ **Edit out mistakes** - Cut long pauses
2. ✅ **Add captions** - Optional but helpful
3. ✅ **Upload to YouTube** - Set as "Unlisted"
4. ✅ **Test playback** - Verify audio/video quality
5. ✅ **Get URL** - For submission form

---

## 📹 RECORDING SOFTWARE

### **Recommended:**

**OBS Studio** (Free, Open Source)

- Download: https://obsproject.com/
- Records screen + audio
- Easy to use
- High quality

**Settings:**

- Resolution: 1920x1080 (1080p)
- Frame rate: 30 fps
- Audio: 128 kbps or higher
- Format: MP4

### **Alternative:**

**Loom** (Free tier available)

- Browser extension
- Quick recording
- Auto-upload

---

## ⏱ TIMING GUIDE

| Segment              | Duration | Cumulative |
| -------------------- | -------- | ---------- |
| Introduction         | 0:30     | 0:30       |
| Gmail Watcher        | 1:30     | 2:00       |
| Email Sending        | 2:00     | 4:00       |
| LinkedIn Posting     | 2:00     | 6:00       |
| Silver Tier Features | 2:00     | 8:00       |
| Architecture         | 1:00     | 9:00       |
| Audit Trail          | 0:30     | 9:30       |
| Conclusion           | 0:30     | 10:00      |

**Total:** 10 minutes maximum

---

## ✅ CHECKLIST

**Before Submitting:**

- [ ] Video is 5-10 minutes
- [ ] All Silver Tier features shown
- [ ] Real email sent and verified
- [ ] Real LinkedIn post published
- [ ] Audio is clear
- [ ] Screen is readable
- [ ] Uploaded to YouTube (Unlisted)
- [ ] URL works
- [ ] Included in submission form

---

**Good luck with your hackathon submission! 🚀**

---

_Demo Video Recording Guide_  
_Hackathon 0 - Silver Tier_  
_AI Employee FTE_
