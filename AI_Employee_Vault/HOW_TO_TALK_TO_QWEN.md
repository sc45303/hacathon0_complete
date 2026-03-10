# HOW TO TALK TO YOUR AI EMPLOYEE

**Quick reference for giving tasks to Qwen**

---

## 🚀 QUICKEST WAY - Use task_creator.py

### Send an Email

```bash
cd AI_Employee_Vault/scripts

python task_creator.py email "client@example.com" "Meeting Request" "Hi, are you free for a call tomorrow at 2pm?"
```

**What happens:**
1. ✅ Task created in `Inbox/`
2. ⏳ Qwen processes it (30 seconds)
3. 📧 Draft created in `Pending_Approval/`
4. 👉 You move to `Approved/` to send
5. ✅ Email sent via MCP

---

### Post to LinkedIn

```bash
python task_creator.py linkedin "Just shipped a major AI update! Our new system automates email, tasks, and social media. Game changer for productivity. #AI #Automation #Productivity"
```

**What happens:**
1. ✅ Task created in `Inbox/`
2. ⏳ Qwen processes it
3. 📝 Post draft in `Pending_Approval/`
4. 👉 You move to `Approved/`
5. ✅ Posted to LinkedIn

---

### Create Any Task

```bash
python task_creator.py task "Follow up with all clients who emailed last week"
```

---

## 📝 MANUAL WAY - Create File in Inbox/

### Example 1: Email Request

Create file: `Inbox/send_email.md`

```markdown
---
type: email
to: boss@company.com
subject: Weekly Update
---

# Please send this email

Hi Team,

Here's the weekly update:
- Completed: Email automation
- In Progress: LinkedIn integration
- Next: Approval workflow

Thanks!

---
Send after approval.
```

**Then wait 30 seconds** - Qwen will process it!

---

### Example 2: LinkedIn Post

Create file: `Inbox/linkedin_post.md`

```markdown
---
type: social_media
post_type: announcement
---

# Post to LinkedIn

Exciting news! We just launched our AI Employee system.

It handles:
✅ Email automation
✅ Task management  
✅ Social media posting
✅ Approval workflows

The future of work is here!

#AI #Automation #Innovation

---
Please post after approval.
```

---

### Example 3: General Task

Create file: `Inbox/followup.md`

```markdown
---
type: task
priority: high
---

# Follow up with prospects

Please send follow-up emails to:
1. john@example.com - Demo request
2. sarah@company.com - Pricing inquiry
3. mike@startup.io - Partnership discussion

---
Create drafts for approval.
```

---

## 🗣️ DIRECT QWEN COMMAND

If you have Qwen CLI installed:

```bash
# In vault folder
qwen "Please create an email draft to client@example.com 
with subject 'Proposal' and body about our services"
```

---

## 📋 APPROVAL PROCESS

After Qwen creates a draft:

### 1. Check Pending Items
```bash
ls Pending_Approval/
```

### 2. Review the Draft
```bash
type Pending_Approval\APPROVAL_*.md
```

### 3. Approve (Move to Approved/)
```bash
move Pending_Approval\APPROVAL_*.md Approved/
```

### 4. System Executes Automatically
- Email sent ✅
- LinkedIn posted ✅
- Task completed ✅

---

## 🎯 COMMON COMMANDS

### Email Commands

```bash
# Send email
python task_creator.py email "to@example.com" "Subject" "Message body"

# Check drafts
ls Pending_Approval\*email*

# Approve email
move Pending_Approval\EMAIL_DRAFT_*.md Approved/
```

---

### LinkedIn Commands

```bash
# Create post
python task_creator.py linkedin "Your post content here"

# Check drafts
ls Pending_Approval\*linkedin*

# Approve post
move Pending_Approval\LINKEDIN_POST_*.md Approved/
```

---

### Task Commands

```bash
# Create task
python task_creator.py task "Task description"

# Check what Qwen is doing
ls Plans/

# Check completed
ls Done/
```

---

## 📊 MONITORING

### Check Qwen's Activity

```bash
# See active plans
ls Plans/

# See recent logs
type Logs\*.jsonl

# Check Dashboard
type Dashboard.md
```

---

### Watch Qwen Work

```bash
# Run in one terminal
python qwen_reasoning_loop.py --continuous

# Then create task in another terminal
python task_creator.py email "test@example.com" "Test" "Hello"

# Watch it process in real-time!
```

---

## 💡 EXAMPLES

### Example 1: Quick Email

```bash
python task_creator.py email "team@company.com" "Lunch Tomorrow" "Team lunch at 12pm tomorrow. See you there!"
```

**Result:** Draft created → You approve → Email sent

---

### Example 2: LinkedIn Announcement

```bash
python task_creator.py linkedin "We're hiring! Join our amazing team as a Senior Developer. Remote-friendly, great benefits. Apply now! #Hiring #Jobs #Tech"
```

**Result:** Post drafted → You approve → Posted to LinkedIn

---

### Example 3: Task Management

```bash
python task_creator.py task "Review all pending invoices and create summary report"
```

**Result:** Qwen creates plan → Executes → Report in Done/

---

## 🔥 PRO TIPS

### 1. Batch Tasks
Create multiple files in Inbox/ at once - Qwen processes them all!

### 2. Use Priority
Add `priority: high` in frontmatter for urgent tasks

### 3. Check Logs
`Logs/*.jsonl` shows everything Qwen did

### 4. Templates
Save templates in `Templates/` for common tasks

---

## ❓ TROUBLESHOOTING

### Qwen Not Processing?

```bash
# Check if running
python qwen_reasoning_loop.py --run-once

# Check Inbox
ls Inbox/

# Check for errors
type Logs\*.jsonl
```

### Draft Not Created?

```bash
# Check Pending_Approval
ls Pending_Approval/

# Run approval workflow
python approval_workflow.py --run-once
```

---

## 📞 QUICK HELP

```bash
# Show task creator help
python task_creator.py --help

# Show Qwen loop help
python qwen_reasoning_loop.py --help

# Show automation help
python silver_tier_automation.py --help
```

---

**That's it! Just create files in Inbox/ and Qwen does the rest! 🎉**

---

*Generated: 2026-03-07*  
*AI Employee Silver Tier*  
*Powered by Qwen*
