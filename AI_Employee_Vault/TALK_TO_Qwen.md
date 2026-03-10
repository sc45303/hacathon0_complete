# TALK TO YOUR AI EMPLOYEE

**Just like you're talking to me now!**

---

## 🚀 QUICK COMMANDS

### Send Email
```bash
cd AI_Employee_Vault/scripts

# Simple
qwen "Send email to john@example.com about meeting tomorrow"

# With message
qwen "Email to client@example.com saying 'Are you free for a call at 2pm?'"

# Detailed
qwen "Send email to boss@company.com with subject 'Report' and body 'Here is the monthly report'"
```

---

### Post to LinkedIn
```bash
# Simple
qwen "Post on LinkedIn about AI automation"

# With content
qwen "Post on LinkedIn about our new product launch"

# Detailed
qwen "LinkedIn post about productivity tips for remote workers"
```

---

### Check Status
```bash
qwen "What's the status?"
qwen "Show pending approvals"
qwen "What tasks are pending?"
```

---

### General Tasks
```bash
qwen "Follow up with all clients from last week"
qwen "Create summary report of this month"
qwen "Review all pending invoices"
```

---

## 💡 HOW IT WORKS

1. **You talk** → Type command in CLI
2. **Qwen listens** → Understands natural language
3. **Qwen acts** → Creates task/draft automatically
4. **You approve** → Move file to Approved/
5. **Done!** → Email sent or LinkedIn posted

---

## 📋 EXAMPLE WORKFLOW

### Example 1: Send Email

**You type:**
```bash
qwen "Send email to team@company.com about lunch tomorrow at 12pm"
```

**Qwen creates draft:**
```
To: team@company.com
Subject: lunch tomorrow at 12pm
```

**You approve:**
```bash
move Pending_Approval\EMAIL_DRAFT_*.md Approved/
```

**Email sent!** ✅

---

### Example 2: LinkedIn Post

**You type:**
```bash
qwen "Post on LinkedIn about our AI Employee system"
```

**Qwen creates draft:**
```
Content: Our AI Employee system automates emails, tasks, and social media
Hashtags: #AI #Automation #Productivity
```

**You approve:**
```bash
move Pending_Approval\LINKEDIN_POST_*.md Approved/
```

**Posted to LinkedIn!** ✅

---

## 🎯 COMMAND PATTERNS

### Email Patterns
```
"Send email to [EMAIL] about [SUBJECT]"
"Email to [EMAIL] saying [MESSAGE]"
"Send to [EMAIL] with subject [SUBJECT] and body [MESSAGE]"
```

### LinkedIn Patterns
```
"Post on LinkedIn about [TOPIC]"
"LinkedIn post about [CONTENT]"
"Create LinkedIn content about [TOPIC]"
```

### Status Patterns
```
"What's the status?"
"Show pending"
"What tasks are pending?"
"Show approvals"
```

---

## ⚡ PRO TIPS

### 1. Batch Commands
Create multiple tasks at once:
```bash
qwen "Email to john@example.com about project"
qwen "Email to jane@example.com about meeting"
qwen "Post on LinkedIn about team success"
```

All will be processed by Qwen within 30 seconds!

---

### 2. Quick Approval
Approve everything at once:
```bash
move Pending_Approval\*.md Approved/
```

---

### 3. Check What Qwen Did
```bash
# See active plans
ls Plans/

# See recent activity
type Logs\*.jsonl

# Check Dashboard
type Dashboard.md
```

---

## 🔥 EVEN EASIER - USE THE BAT FILE

```bash
# From scripts folder
qwen "Send email to test@example.com about testing"

# Same as running:
python qwen_employee.py "Send email to test@example.com about testing"
```

---

## 📝 COMPLETE EXAMPLES

### Email Examples

```bash
# Simple meeting request
qwen "Send email to client@example.com about meeting next week"

# Follow up
qwen "Email to prospect@company.com saying 'Following up on our conversation'"

# Report submission
qwen "Send email to manager@company.com with subject 'Monthly Report' and body 'Please find attached the monthly report'"

# Team announcement
qwen "Email to team@company.com about office party on Friday"
```

---

### LinkedIn Examples

```bash
# Product announcement
qwen "Post on LinkedIn about our new AI Employee system"

# Thought leadership
qwen "LinkedIn post about the future of AI in business"

# Company culture
qwen "Post on LinkedIn about our amazing team"

# Industry insights
qwen "LinkedIn content about automation trends in 2026"
```

---

### Status Examples

```bash
# Quick status
qwen "What's the status?"

# Pending items
qwen "Show pending approvals"

# Task list
qwen "What tasks are in the inbox?"
```

---

## ❓ TROUBLESHOOTING

### Qwen Not Responding?
```bash
# Make sure automation is running
python silver_tier_automation.py --continuous
```

### Draft Not Created?
```bash
# Check for errors
type Logs\*.jsonl

# Try again with simpler command
qwen "Email to test@example.com about test"
```

### Can't Approve?
```bash
# Check Pending_Approval folder
ls Pending_Approval/

# Use full path
move C:\Path\To\Pending_Approval\*.md Approved/
```

---

## 🎉 THAT'S IT!

**Just talk naturally and Qwen will understand:**

- "Send email to..."
- "Post on LinkedIn..."
- "What's pending?"
- "Show status"

**Qwen does the rest!** 🚀

---

*Generated: 2026-03-07*  
*AI Employee Silver Tier*  
*Powered by Qwen*
