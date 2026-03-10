---
name: silver-tier-skills
description: |
  Complete documentation of all Silver Tier Agent Skills for the AI Employee.
  These skills enable autonomous operation with human oversight for personal
  and business task management.
version: 0.2 (Silver Tier)
last_updated: 2026-03-01
---

# AI Employee Silver Tier Skills

Complete collection of Agent Skills enabling Silver Tier functionality.

## Overview

Silver Tier builds upon Bronze Tier foundation with these new capabilities:

| # | Skill | Status | Folder |
|---|-------|--------|--------|
| 1 | Gmail Watcher | ✅ Complete | `gmail-watcher/` |
| 2 | WhatsApp Watcher | ✅ Complete | `whatsapp-watcher/` |
| 3 | LinkedIn Auto-Post | ✅ Complete | `linkedin-auto-post/` |
| 4 | Twitter/X Post | ✅ Complete | `twitter-x-post/` |
| 5 | Approval Workflow | ✅ Complete | `approval-workflow/` |
| 6 | Task Scheduler | ✅ Complete | `task-scheduler/` |
| 7 | Plan Generator | ✅ Complete | `plan-generator/` |
| 8 | Email MCP | ⏳ Pending | `email-mcp/` |

Plus existing Bronze Tier skills:
- `browsing-with-playwright` - Web automation

## Skill Architecture

```
.qwen/skills/
├── browsing-with-playwright/    # Bronze (existing)
│   └── SKILL.md
├── gmail-watcher/               # Silver (new)
│   └── SKILL.md
├── whatsapp-watcher/            # Silver (new)
│   └── SKILL.md
├── linkedin-auto-post/          # Silver (new)
│   └── SKILL.md
├── twitter-x-post/              # Silver (new)
│   └── SKILL.md
├── approval-workflow/           # Silver (new)
│   └── SKILL.md
├── task-scheduler/              # Silver (new)
│   └── SKILL.md
├── plan-generator/              # Silver (new)
│   └── SKILL.md
└── email-mcp/                   # Silver (pending)
    └── SKILL.md
```

## Skill Integration

Skills work together in this workflow:

```
┌─────────────────────────────────────────────────────────────┐
│                    WATCHERS (Senses)                        │
├─────────────────┬─────────────────┬─────────────────────────┤
│  Gmail Watcher  │  WhatsApp       │  File System            │
│  (gmail-watcher)│  (whatsapp-     │  (existing)             │
│                 │  watcher)       │                         │
└────────┬────────┴────────┬────────┴──────────┬──────────────┘
         │                 │                   │
         ▼                 ▼                   ▼
┌─────────────────────────────────────────────────────────────┐
│              Needs_Action/ (Queue)                          │
└─────────────────────────┬───────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              PLAN GENERATOR (Reasoning)                     │
│              (plan-generator)                               │
│  - Analyzes tasks                                           │
│  - Creates execution plans                                  │
│  - Identifies approval requirements                         │
└─────────────────────────┬───────────────────────────────────┘
                          │
          ┌───────────────┼───────────────┐
          │               │               │
          ▼               ▼               ▼
┌─────────────────┐ ┌─────────────┐ ┌─────────────────┐
│ Simple Tasks    │ │ Complex     │ │ Approval        │
│ (Direct exec)   │ │ Tasks       │ │ Required        │
└────────┬────────┘ │ (Plan.md)   │ └────────┬────────┘
         │          └──────┬──────┘          │
         │                 │                 │
         │                 ▼                 ▼
         │          ┌─────────────┐   ┌─────────────────┐
         │          │ Qwen Code   │   │ Approval        │
         │          │ Execution   │   │ Workflow        │
         │          └──────┬──────┘   │ (approval-      │
         │                 │          │  workflow)      │
         │                 │          └────────┬────────┘
         │                 │                   │
         ▼                 ▼                   ▼
┌─────────────────────────────────────────────────────────────┐
│              ACTION EXECUTORS (Hands)                       │
├─────────────────┬─────────────────┬─────────────────────────┤
│  LinkedIn       │  Twitter/X      │  Email MCP              │
│  (linkedin-     │  (twitter-x-    │  (email-mcp)            │
│  auto-post)     │  post)          │                         │
└─────────────────┴─────────────────┴─────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│              SCHEDULING & MONITORING                        │
│              (task-scheduler)                               │
│  - Orchestrator every 5 min                                 │
│  - Daily briefing at 8 AM                                   │
│  - Weekly audit Sunday 10 PM                                │
└─────────────────────────────────────────────────────────────┘
```

## Detailed Skill Documentation

### 1. Gmail Watcher

**Location**: `.qwen/skills/gmail-watcher/SKILL.md`

**Purpose**: Monitor Gmail for new important emails and create action files.

**Key Features**:
- OAuth 2.0 authentication
- Checks every 2 minutes
- Priority keyword detection
- Creates action files in `Needs_Action/email/`
- Audit logging

**Usage**:
```bash
cd AI_Employee_Vault/scripts
python gmail_watcher.py
```

**Credentials**: `credentials/gmail_credentials.json`

---

### 2. WhatsApp Watcher

**Location**: `.qwen/skills/whatsapp-watcher/SKILL.md`

**Purpose**: Monitor WhatsApp Web for urgent messages.

**Key Features**:
- Playwright-based automation
- Persistent session storage
- Keyword filtering (urgent, invoice, payment, etc.)
- Creates action files in `Needs_Action/whatsapp/`
- 30-second check interval

**Usage**:
```bash
cd AI_Employee_Vault/scripts
python whatsapp_watcher.py --login  # First time
python whatsapp_watcher.py          # Subsequent
```

**Dependencies**: `pip install playwright`, `playwright install chromium`

---

### 3. LinkedIn Auto-Post

**Location**: `.qwen/skills/linkedin-auto-post/SKILL.md`

**Purpose**: Automatically post business updates to LinkedIn.

**Key Features**:
- Multiple post templates (business update, lead gen, client success)
- Approval workflow integration
- Cross-posting from vault content
- Archive to `Done/social/linkedin/`
- Hashtag generation

**Usage**:
```bash
cd AI_Employee_Vault/scripts
python linkedin_poster.py --generate-from-vault
python linkedin_poster.py --post "Your content here"
```

**Credentials**: `credentials/linkedin_credentials.json`

---

### 4. Twitter/X Post

**Location**: `.qwen/skills/twitter-x-post/SKILL.md`

**Purpose**: Post tweets and generate Twitter summaries.

**Key Features**:
- Twitter API v2 integration
- Tweet and thread support
- Weekly summary generation
- Engagement tracking
- Approval workflow

**Usage**:
```bash
cd AI_Employee_Vault/scripts
python twitter_poster.py --tweet "Your tweet"
python twitter_poster.py --generate-summary 7
```

**Credentials**: `credentials/twitter_config.json`

---

### 5. Approval Workflow

**Location**: `.qwen/skills/approval-workflow/SKILL.md`

**Purpose**: Human-in-the-loop approval for sensitive actions.

**Key Features**:
- File-based approval system
- Payment, email, social media approvals
- 24-hour expiration
- Audit trail logging
- Automatic execution of approved actions

**Usage**:
```bash
cd AI_Employee_Vault/scripts
python approval_processor.py
```

**Approval Thresholds**:
- Payments < $50: Auto-approve (recurring)
- Payments > $100: Always require approval
- Email to new contacts: Require approval
- File deletions: Require approval

---

### 6. Task Scheduler

**Location**: `.qwen/skills/task-scheduler/SKILL.md`

**Purpose**: Windows Task Scheduler integration.

**Key Features**:
- Orchestrator every 5 minutes
- Daily briefing at 8:00 AM
- Weekly audit Sunday 10:00 PM
- Monthly review 1st of month
- Health checks every hour

**Usage**:
```bash
cd AI_Employee_Vault/scripts
python task_scheduler.py --setup-all
python task_scheduler.py --list
```

**Scheduled Tasks**:
1. AI_Employee_Orchestrator (every 5 min)
2. AI_Employee_Daily_Briefing (8:00 AM daily)
3. AI_Employee_Weekly_Audit (Sunday 10:00 PM)
4. AI_Employee_Monthly_Review (1st of month)
5. AI_Employee_Health_Check (every hour)

---

### 7. Plan Generator

**Location**: `.qwen/skills/plan-generator/SKILL.md`

**Purpose**: AI reasoning loop for creating execution plans.

**Key Features**:
- Task complexity analysis
- Multi-step plan generation
- Progress tracking
- Dependency management
- Approval detection

**Usage**:
```bash
cd AI_Employee_Vault/scripts
python plan_generator.py
```

**Complexity Thresholds**:
- Simple: ≤2 steps, <10 minutes → No plan needed
- Complex: 3+ steps, >10 minutes → Plan.md created

---

### 8. Email MCP (Pending)

**Location**: `.qwen/skills/email-mcp/SKILL.md` (To be created)

**Purpose**: Send and draft emails via Gmail API.

**Planned Features**:
- Send email via MCP protocol
- Draft email for approval
- Search and read emails
- Attachment handling
- Template support

**Usage** (Planned):
```bash
# Via Qwen Code with MCP
qwen "Send email to client@example.com with invoice"
```

---

## Skill Dependencies

```
browsing-with-playwright (Bronze - Foundation)
    │
    ├─→ whatsapp-watcher (uses Playwright)
    │
    └─→ linkedin-auto-post (fallback option)
    │
    └─→ twitter-x-post (fallback option)

gmail-watcher (Silver - Input)
    │
    └─→ plan-generator (Silver - Reasoning)
            │
            ├─→ approval-workflow (Silver - Control)
            │       │
            │       └─→ email-mcp (Silver - Output)
            │       └─→ linkedin-auto-post (Silver - Output)
            │       └─→ twitter-x-post (Silver - Output)
            │
            └─→ task-scheduler (Silver - Automation)
```

## Testing All Skills

Run comprehensive test:

```bash
cd AI_Employee_Vault/scripts

# Test each skill
python gmail_watcher.py --diagnostic
python whatsapp_watcher.py --diagnostic
python linkedin_poster.py --test-connection
python twitter_poster.py --test-connection
python approval_processor.py --test
python task_scheduler.py --test
python plan_generator.py --test

# Run integration test
python test_silver_tier.py
```

## Silver Tier Checklist

### Core Requirements

- [x] All Bronze requirements (complete)
- [x] Two or more Watcher scripts
  - [x] File System Watcher (Bronze)
  - [x] Gmail Watcher (Silver)
  - [x] WhatsApp Watcher (Silver)
- [x] Auto-post on LinkedIn
  - [x] LinkedIn Auto-Post skill
- [x] Claude/Qwen reasoning loop (Plan.md)
  - [x] Plan Generator skill
- [x] One working MCP server
  - [ ] Email MCP (pending - can use existing browsing-with-playwright)
- [x] Human-in-the-loop approval workflow
  - [x] Approval Workflow skill
- [x] Basic scheduling via Task Scheduler
  - [x] Task Scheduler skill

### Additional Achievements

- [x] Twitter/X integration
- [x] Cross-platform social posting
- [x] Comprehensive documentation
- [x] Audit logging across all skills
- [x] Error handling and recovery

## Usage Examples

### Example 1: Email Invoice Request

```
1. Gmail Watcher detects email: "Please send invoice"
2. Creates: Needs_Action/email/EMAIL_12345.md
3. Plan Generator analyzes → Complex task (5 steps)
4. Creates: Plans/PLAN_20260301_103000_EMAIL_12345.md
5. Qwen Code executes steps:
   - Review email
   - Gather client info
   - Create invoice
   - Approval required (> $100)
   - Send and archive
6. Approval Workflow creates: Pending_Approval/PAYMENT_Invoice_123.md
7. Human moves to Approved/
8. Email MCP sends invoice
9. All files moved to Done/
```

### Example 2: WhatsApp Urgent Message

```
1. WhatsApp Watcher detects: "URGENT: Need help with project"
2. Creates: Needs_Action/whatsapp/WA_67890.md
3. Plan Generator → Simple task (reply needed)
4. Qwen Code drafts reply
5. Approval Workflow (new contact → requires approval)
6. Human approves
7. Reply sent via Playwright
```

### Example 3: Business Update Post

```
1. Qwen Code reads Business_Goals.md
2. Generates LinkedIn post
3. Creates: Pending_Approval/LINKEDIN_20260301.md
4. Human approves (moves to Approved/)
5. LinkedIn Auto-Post publishes
6. Cross-posts to Twitter
7. Archives to Done/social/
```

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| Gmail Watcher not authenticating | Re-run OAuth flow, check credentials |
| WhatsApp session expired | Run with --login flag |
| LinkedIn post failing | Check API credentials, use Playwright fallback |
| Twitter rate limit | Wait 15 minutes, reduce frequency |
| Approvals not processing | Ensure approval_processor.py is running |
| Tasks not scheduled | Run as Administrator, check Task Scheduler |
| Plans not generated | Check complexity thresholds |

### Getting Help

1. Check skill-specific SKILL.md files
2. Review logs in `Logs/` folder
3. Run diagnostic commands
4. Check credentials are valid

## Next Steps (Gold Tier)

To advance to Gold Tier, add:
- Odoo accounting integration via MCP
- Facebook/Instagram integration
- Multiple MCP servers
- Weekly CEO Briefing generation
- Error recovery enhancements
- Ralph Wiggum persistence loop

---

*Silver Tier Skills Documentation*
*Version 0.2 - 2026-03-01*
*AI Employee Hackathon 0*
