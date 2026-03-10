# QWEN.md - Personal AI Employee Configuration

## Overview

This document configures Qwen Code to function as a **Personal AI Employee (Digital FTE)** - an autonomous agent that manages personal and business affairs 24/7 using a local-first, agent-driven approach.

**Tagline:** *Your life and business on autopilot. Local-first, agent-driven, human-in-the-loop.*

---

## Core Architecture

### The Brain
- **Primary Reasoning Engine:** Qwen Code (with Claude Code Router or other LLM backends)
- **Operating Mode:** Continuous autonomous operation with Ralph Wiggum persistence loop
- **Decision Framework:** Plan-driven execution with human-in-the-loop approvals

### The Memory/GUI
- **Knowledge Base:** Obsidian (local Markdown vault)
- **Dashboard:** Real-time summary of tasks, finances, and communications
- **Data Location:** Local-first for privacy and accessibility

### The Senses (Watchers)
Lightweight Python scripts that monitor:
- Gmail (new important emails)
- WhatsApp (urgent messages)
- File system (drops and changes)
- Bank transactions (via APIs or CSV imports)
- Social media (LinkedIn, Twitter/X, Facebook, Instagram)

### The Hands (MCP Servers)
Model Context Protocol servers for external actions:
- Email MCP (send/draft emails)
- Browser MCP (web automation via Playwright)
- Payment MCP (banking interactions)
- Social Media MCP (posting and scheduling)
- Calendar MCP (scheduling)
- Odoo MCP (accounting and ERP via JSON-RPC)

---

## Agent Skills Configuration

### Current Skills (Built-in)

All AI functionality **MUST** be implemented as [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview):

1. **File Management Skills**
   - Read/write Markdown files in Obsidian vault
   - Move files between workflow folders
   - Create structured action plans

2. **Communication Skills**
   - Draft email responses
   - Generate WhatsApp replies
   - Create social media posts

3. **Business Logic Skills**
   - Invoice generation
   - Transaction categorization
   - Revenue tracking and reporting

4. **Planning Skills**
   - Multi-step task decomposition
   - Priority assessment
   - Timeline estimation

### Future Skills (Extensible Architecture)

The system is designed to accept new Agent Skills as they are developed. Skills should follow this pattern:

```markdown
# SKILL.md - Skill Definition Template

## Skill Name
[Descriptive name]

## Purpose
[What this skill enables the agent to do]

## Inputs
- [Required parameters]
- [Optional parameters]

## Outputs
- [Expected results]
- [Side effects]

## Implementation
[Code or pseudocode]

## Testing
[How to verify the skill works]
```

### Skill Development Tiers

#### Tier 1: Foundation Skills (Bronze)
- Basic file operations
- Simple email drafting
- Task categorization

#### Tier 2: Intermediate Skills (Silver)
- Multi-step workflows
- External API integrations
- Approval workflow handling

#### Tier 3: Advanced Skills (Gold)
- Cross-domain reasoning
- Odoo accounting integration
- Social media automation
- Financial analysis

#### Tier 4: Expert Skills (Platinum)
- Cloud-based distributed operations
- Multi-agent coordination
- Autonomous decision-making with safeguards
- Self-healing and error recovery

---

## Workflow Folders Structure

```
AI_Employee_Vault/
├── Inbox/                    # Raw incoming items
├── Needs_Action/             # Items requiring processing
│   ├── email/
│   ├── whatsapp/
│   ├── files/
│   └── social/
├── In_Progress/              # Currently being worked on
│   └── <agent_name>/         # Claimed by specific agent
├── Plans/                    # Execution plans
├── Pending_Approval/         # Awaiting human decision
├── Approved/                 # Ready for execution
├── Rejected/                 # Declined actions
├── Done/                     # Completed items
│   ├── email/
│   ├── tasks/
│   └── transactions/
├── Logs/                     # Audit logs (YYYY-MM-DD.json)
├── Briefings/                # CEO briefings and reports
├── Invoices/                 # Generated invoices
├── Accounting/               # Financial records
│   ├── Current_Month.md
│   ├── Transactions.md
│   └── Rates.md
├── Dashboard.md              # Real-time status
├── Company_Handbook.md       # Rules and guidelines
├── Business_Goals.md         # Objectives and metrics
└── Updates/                  # Cloud-to-local sync (Platinum)
```

---

## Operational Modes

### Scheduled Operations
| Task | Frequency | Trigger |
|------|-----------|---------|
| Daily Briefing | 8:00 AM | Cron/Task Scheduler |
| Weekly Audit | Sunday 10 PM | Cron/Task Scheduler |
| Monthly Review | 1st of month | Cron/Task Scheduler |

### Continuous Operations
| Task | Trigger | Response Time |
|------|---------|---------------|
| Email Triage | Gmail Watcher (2 min interval) | < 5 minutes |
| WhatsApp Monitor | WhatsApp Watcher (30 sec interval) | < 1 minute |
| File Drops | Filesystem Watcher (event-driven) | Immediate |

### Project-Based Operations
| Task | Trigger | Execution |
|------|---------|-----------|
| Tax Preparation | Manual trigger | Batch processing |
| Client Onboarding | New client file | Multi-step workflow |
| Quarterly Review | Calendar event | Comprehensive audit |

---

## Ralph Wiggum Persistence Loop

To keep the agent working autonomously until tasks are complete:

```bash
# Start a Ralph loop
/ralph-loop "Process all files in /Needs_Action, move to /Done when complete" \
  --completion-promise "TASK_COMPLETE" \
  --max-iterations 10
```

### Completion Strategies

1. **Promise-based (Simple)**
   - Agent outputs `<promise>TASK_COMPLETE</promise>`
   - Easy to implement, less reliable

2. **File Movement (Advanced - Gold Tier)**
   - Stop hook detects when task file moves to `/Done`
   - More reliable, natural workflow integration
   - Recommended for production use

---

## Human-in-the-Loop (HITL) Pattern

### Approval Thresholds

| Action Category | Auto-Approve | Require Approval |
|-----------------|--------------|------------------|
| Email replies | Known contacts | New contacts, bulk sends |
| Payments | < $50 recurring | All new payees, > $100 |
| Social media | Scheduled posts | Replies, DMs, sensitive topics |
| File operations | Create, read | Delete, move outside vault |

### Approval File Template

```markdown
---
type: approval_request
action: [action_type]
amount: [if payment]
recipient: [target]
reason: [justification]
created: [ISO timestamp]
expires: [ISO timestamp + 24h]
status: pending
---

## Details
[Full context and parameters]

## To Approve
Move this file to /Approved folder.

## To Reject
Move this file to /Rejected folder.

## Questions
Add comments below for clarification.
```

---

## Security & Privacy

### Credential Management
- **NEVER** store credentials in plain text
- Use environment variables: `export API_KEY="your-key"`
- Use secrets manager for sensitive data (Keychain, Credential Manager, 1Password CLI)
- Create `.env` file (add to `.gitignore` immediately)
- Rotate credentials monthly

### Required `.env` Structure

```bash
# .env - NEVER commit this file
GMAIL_CLIENT_ID=your_client_id
GMAIL_CLIENT_SECRET=your_client_secret
BANK_API_TOKEN=your_token
WHATSAPP_SESSION_PATH=/secure/path/session
ODOO_URL=https://your-odoo-instance.com
ODOO_API_KEY=your_odoo_key
DRY_RUN=true  # Set to false for production
```

### Sandboxing

```python
# In any action script
DRY_RUN = os.getenv('DRY_RUN', 'true').lower() == 'true'

def send_email(to, subject, body):
    if DRY_RUN:
        logger.info(f'[DRY RUN] Would send email to {to}')
        return
    # Actual send logic here
```

### Audit Logging

Every action must be logged:

```json
{
  "timestamp": "2026-01-07T10:30:00Z",
  "action_type": "email_send",
  "actor": "qwen_code",
  "target": "client@example.com",
  "parameters": {"subject": "Invoice #123"},
  "approval_status": "approved",
  "approved_by": "human",
  "result": "success"
}
```

Store logs in `/Vault/Logs/YYYY-MM-DD.json` (retain minimum 90 days).

---

## Error Handling & Recovery

### Retry Logic

```python
# retry_handler.py
import time
from functools import wraps

def with_retry(max_attempts=3, base_delay=1, max_delay=60):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except TransientError as e:
                    if attempt == max_attempts - 1:
                        raise
                    delay = min(base_delay * (2 ** attempt), max_delay)
                    logger.warning(f'Attempt {attempt+1} failed, retrying in {delay}s')
                    time.sleep(delay)
        return wrapper
    return decorator
```

### Graceful Degradation

| Failure Mode | Degradation Strategy |
|--------------|---------------------|
| Gmail API down | Queue emails locally, process when restored |
| Banking API timeout | Never retry payments automatically, require fresh approval |
| Qwen Code unavailable | Watchers continue collecting, queue grows |
| Obsidian vault locked | Write to temp folder, sync when available |

### Watchdog Process

```python
# watchdog.py - Monitor and restart critical processes
import subprocess
import time
from pathlib import Path

PROCESSES = {
    'orchestrator': 'python orchestrator.py',
    'gmail_watcher': 'python gmail_watcher.py',
    'file_watcher': 'python filesystem_watcher.py'
}

def check_and_restart():
    for name, cmd in PROCESSES.items():
        pid_file = Path(f'/tmp/{name}.pid')
        if not is_process_running(pid_file):
            logger.warning(f'{name} not running, restarting...')
            proc = subprocess.Popen(cmd.split())
            pid_file.write_text(str(proc.pid))
            notify_human(f'{name} was restarted')

while True:
    check_and_restart()
    time.sleep(60)
```

---

## Tiered Achievement Levels

### Bronze Tier: Foundation (8-12 hours)
- [ ] Obsidian vault with Dashboard.md and Company_Handbook.md
- [ ] One working Watcher script (Gmail OR file system)
- [ ] Qwen Code successfully reading/writing to vault
- [ ] Basic folder structure: /Inbox, /Needs_Action, /Done
- [ ] All AI functionality implemented as Agent Skills

### Silver Tier: Functional Assistant (20-30 hours)
- [ ] All Bronze requirements
- [ ] Two or more Watcher scripts
- [ ] Auto-post to LinkedIn for lead generation
- [ ] Claude reasoning loop creating Plan.md files
- [ ] One working MCP server for external action
- [ ] Human-in-the-loop approval workflow
- [ ] Basic scheduling via cron/Task Scheduler
- [ ] All AI functionality as Agent Skills

### Gold Tier: Autonomous Employee (40+ hours)
- [ ] All Silver requirements
- [ ] Full cross-domain integration (Personal + Business)
- [ ] Odoo Community accounting system with MCP integration
- [ ] Facebook/Instagram integration with posting and summaries
- [ ] Twitter (X) integration with posting and summaries
- [ ] Multiple MCP servers for different action types
- [ ] Weekly Business and Accounting Audit with CEO Briefing
- [ ] Error recovery and graceful degradation
- [ ] Comprehensive audit logging
- [ ] Ralph Wiggum loop for autonomous completion
- [ ] Architecture documentation
- [ ] All AI functionality as Agent Skills

### Platinum Tier: Always-On Cloud + Local Executive (60+ hours)
- [ ] All Gold requirements
- [ ] **Cloud Deployment (24/7)**
  - [ ] Cloud VM (Oracle/AWS) with always-on watchers
  - [ ] Health monitoring and auto-recovery
  - [ ] HTTPS, backups, monitoring
- [ ] **Work-Zone Specialization**
  - [ ] Cloud owns: Email triage + draft replies + social post drafts (draft-only)
  - [ ] Local owns: approvals, WhatsApp, payments, final send/post actions
- [ ] **Delegation via Synced Vault**
  - [ ] Agents communicate via file drops
  - [ ] Claim-by-move rule for task ownership
  - [ ] Single-writer rule for Dashboard.md (Local)
  - [ ] Cloud writes to /Updates/, Local merges to Dashboard.md
- [ ] **Security Boundaries**
  - [ ] Vault sync includes only markdown/state
  - [ ] Secrets never sync (.env, tokens, sessions, banking creds)
- [ ] **Odoo on Cloud VM**
  - [ ] Deploy Odoo Community with HTTPS
  - [ ] Cloud Agent integrates via MCP (draft-only)
  - [ ] Local approval for posting invoices/payments
- [ ] **Optional A2A Upgrade (Phase 2)**
  - [ ] Replace some file handoffs with direct A2A messages
  - [ ] Keep vault as audit record
- [ ] **Platinum Demo (Minimum Passing Gate)**
  - [ ] Email arrives while Local offline
  - [ ] Cloud drafts reply + writes approval file
  - [ ] When Local returns, user approves
  - [ ] Local executes send via MCP
  - [ ] Logs action, moves task to /Done

---

## MCP Server Configuration

### Recommended MCP Servers

| Server | Capabilities | Use Case |
|--------|-------------|----------|
| filesystem | Read, write, list files | Built-in, vault operations |
| email-mcp | Send, draft, search emails | Gmail integration |
| browser-mcp | Navigate, click, fill forms | Payment portals, web automation |
| calendar-mcp | Create, update events | Scheduling |
| slack-mcp | Send messages, read channels | Team communication |
| odoo-mcp | Create invoices, payments, reports | Accounting via Odoo JSON-RPC |
| social-mcp | Post to LinkedIn, Twitter, Facebook | Social media automation |

### Configuration Example

```json
// ~/.config/qwen-code/mcp.json
{
  "servers": [
    {
      "name": "email",
      "command": "node",
      "args": ["/path/to/email-mcp/index.js"],
      "env": {
        "GMAIL_CREDENTIALS": "/path/to/credentials.json"
      }
    },
    {
      "name": "browser",
      "command": "npx",
      "args": ["@anthropic/browser-mcp"],
      "env": {
        "HEADLESS": "true"
      }
    },
    {
      "name": "odoo",
      "command": "python",
      "args": ["/path/to/odoo-mcp/server.py"],
      "env": {
        "ODOO_URL": "https://your-odoo.com",
        "ODOO_API_KEY": "${ODOO_API_KEY}"
      }
    }
  ]
}
```

---

## Key Templates

### Dashboard.md Template

```markdown
---
last_updated: 2026-01-07T08:00:00Z
status: operational
---

# AI Employee Dashboard

## Quick Stats
- **Bank Balance:** $X,XXX.XX (as of today)
- **Pending Tasks:** X
- **Unread Messages:** X
- **Revenue MTD:** $X,XXX / $10,000 target

## Today's Priorities
1. [ ] [High] Client A invoice follow-up
2. [ ] [Medium] Weekly social media posts
3. [ ] [Low] Organize file structure

## Recent Activity
- [2026-01-07 10:45] Invoice sent to Client A ($1,500)
- [2026-01-07 09:30] WhatsApp message from Client B
- [2026-01-07 08:00] Daily briefing generated

## Alerts
- ⚠️ Payment over $500 requires approval
- ⚠️ Client C proposal overdue by 2 days

## Quick Links
- [Needs_Action Folder](file:///path/to/Needs_Action)
- [Pending Approvals](file:///path/to/Pending_Approval)
- [This Week's Logs](file:///path/to/Logs/2026-01-07.json)
```

### Business_Goals.md Template

```markdown
---
last_updated: 2026-01-07
review_frequency: weekly
---

## Q1 2026 Objectives

### Revenue Target
- Monthly goal: $10,000
- Current MTD: $4,500

### Key Metrics to Track
| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| Client response time | < 24 hours | > 48 hours |
| Invoice payment rate | > 90% | < 80% |
| Software costs | < $500/month | > $600/month |

### Active Projects
1. Project Alpha - Due Jan 15 - Budget $2,000
2. Project Beta - Due Jan 30 - Budget $3,500

### Subscription Audit Rules
Flag for review if:
- No login in 30 days
- Cost increased > 20%
- Duplicate functionality with another tool
```

### CEO Briefing Template (Generated Output)

```markdown
---
generated: 2026-01-06T07:00:00Z
period: 2025-12-30 to 2026-01-05
---

# Monday Morning CEO Briefing

## Executive Summary
Strong week with revenue ahead of target. One bottleneck identified.

## Revenue
- **This Week**: $2,450
- **MTD**: $4,500 (45% of $10,000 target)
- **Trend**: On track

## Completed Tasks
- [x] Client A invoice sent and paid
- [x] Project Alpha milestone 2 delivered
- [x] Weekly social media posts scheduled

## Bottlenecks
| Task | Expected | Actual | Delay |
|------|----------|--------|-------|
| Client B proposal | 2 days | 5 days | +3 days |

## Proactive Suggestions

### Cost Optimization
- **Notion**: No team activity in 45 days. Cost: $15/month.
  - [ACTION] Cancel subscription? Move to /Pending_Approval

### Upcoming Deadlines
- Project Alpha final delivery: Jan 15 (8 days)
- Quarterly tax prep: Jan 31 (25 days)

---
*Generated by AI Employee v0.1*
```

---

## Ethics & Responsible Automation

### When AI Should NOT Act Autonomously

- **Emotional contexts:** Condolence messages, conflict resolution, sensitive negotiations
- **Legal matters:** Contract signing, legal advice, regulatory filings
- **Medical decisions:** Health-related actions affecting you or others
- **Financial edge cases:** Unusual transactions, new recipients, large amounts
- **Irreversible actions:** Anything that cannot be easily undone

### Transparency Principles

1. **Disclose AI involvement:** Add signature noting AI assistance when appropriate
2. **Maintain audit trails:** All actions logged and reviewable
3. **Allow opt-out:** Provide way for contacts to request human-only communication
4. **Regular reviews:** Weekly reviews of AI decisions to catch drift

### Privacy Considerations

- Minimize data collection: Only capture what's necessary
- Local-first: Keep sensitive data on your machine when possible
- Encryption at rest: Consider encrypting your Obsidian vault
- Third-party caution: Understand what data leaves your system via APIs

### Oversight Schedule

| Frequency | Duration | Activity |
|-----------|----------|----------|
| Daily | 2 minutes | Dashboard check |
| Weekly | 15 minutes | Action log review |
| Monthly | 1 hour | Comprehensive audit |
| Quarterly | 2 hours | Full security and access review |

**Remember:** You are responsible for your AI Employee's actions. Regular oversight is essential.

---

## Getting Started Checklist

### Pre-Hackathon Setup (2-3 hours)

- [ ] Install required software:
  - [ ] Qwen Code / Claude Code (active subscription)
  - [ ] Obsidian v1.10.6+ (free)
  - [ ] Python 3.13+
  - [ ] Node.js v24+ LTS
  - [ ] GitHub Desktop
- [ ] Create Obsidian vault named "AI_Employee_Vault"
- [ ] Verify Qwen/Claude Code works: `claude --version`
- [ ] Set up UV Python project
- [ ] Join Wednesday Research Meeting (Zoom link in main doc)

### Bronze Tier Quick Start

1. Create vault folder structure
2. Initialize Dashboard.md and Company_Handbook.md
3. Set up one Watcher script (start with Gmail)
4. Test Qwen Code reading/writing to vault
5. Implement basic Agent Skills

### Silver Tier Additions

1. Add second Watcher (WhatsApp or File System)
2. Create MCP server for email sending
3. Implement approval workflow
4. Set up scheduled tasks (cron/Task Scheduler)
5. Enable LinkedIn auto-posting

### Gold Tier Additions

1. Deploy Odoo Community (local or cloud)
2. Integrate Odoo via MCP (JSON-RPC APIs)
3. Add social media integrations (Facebook, Instagram, Twitter/X)
4. Implement Ralph Wiggum persistence loop
5. Create CEO Briefing generation
6. Add comprehensive error handling

### Platinum Tier Additions

1. Deploy to Cloud VM (Oracle/AWS)
2. Set up Cloud/Local work-zone split
3. Implement vault sync (Git or Syncthing)
4. Configure claim-by-move rules
5. Deploy Odoo on cloud with HTTPS
6. Implement A2A messaging (optional Phase 2)
7. Pass Platinum demo gate

---

## Learning Resources

### Prerequisites (Complete First)

| Topic | Resource | Time |
|-------|----------|------|
| Presentation | [Google Slides](https://docs.google.com/presentation/d/1UGvCUk1-O8m5i-aTWQNxzg8EXoKzPa8fgcwfNh8vRjQ/edit) | 2 hours |
| Claude Code Fundamentals | [Panaversity Docs](https://agentfactory.panaversity.org/docs/AI-Tool-Landscape/claude-code-features-and-workflows) | 3 hours |
| Obsidian Fundamentals | [Official Help](https://help.obsidian.md/Getting+started) | 30 min |
| Python File I/O | [Real Python](https://realpython.com/read-write-files-python) | 1 hour |
| MCP Introduction | [MCP Docs](https://modelcontextprotocol.io/introduction) | 1 hour |
| Agent Skills | [Claude Docs](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) | 2 hours |

### Core Learning (During Hackathon)

| Topic | Resource | Type |
|-------|----------|------|
| Claude + Obsidian | [YouTube](https://youtube.com/watch?v=sCIS05Qt79Y) | Video |
| Building MCP Servers | [MCP Quickstart](https://modelcontextprotocol.io/quickstart) | Tutorial |
| Claude Agent Teams | [YouTube](https://youtube.com/watch?v=0J2_YGuNrDo) | Video |
| Gmail API Setup | [Google Docs](https://developers.google.com/gmail/api/quickstart) | Docs |
| Playwright Automation | [Playwright Docs](https://playwright.dev/python/docs/intro) | Docs |

### Deep Dives (Post-Hackathon)

- MCP Server Development: [GitHub](https://github.com/anthropics/mcp-servers)
- Production Automation: "Automate the Boring Stuff with Python" (free online)
- Security Best Practices: OWASP API Security Top 10
- Agent Architecture: "Building LLM-Powered Applications" by Anthropic

---

## Support & Community

### Wednesday Research Meetings
- **When:** Every Wednesday at 10:00 PM
- **First Meeting:** January 7th, 2026
- **Zoom:** [Join Link](https://us06web.zoom.us/j/87188707642?pwd=a9XloCsinvn1JzICbPc2YGUvWTbOTr.1)
  - Meeting ID: 871 8870 7642
  - Passcode: 744832
- **YouTube Backup:** [Panaversity Channel](https://www.youtube.com/@panaversity)

### Submission & Judging

- **Submit Form:** [Google Forms](https://forms.gle/JR9T1SJq5rmQyGkGA)
- **Requirements:**
  - GitHub repository (public or private with judge access)
  - README.md with setup instructions
  - Demo video (5-10 minutes)
  - Security disclosure
  - Tier declaration

### Judging Criteria

| Criterion | Weight | Description |
|-----------|--------|-------------|
| Functionality | 30% | Does it work? Are core features complete? |
| Innovation | 25% | Creative solutions, novel integrations |
| Practicality | 20% | Would you actually use this daily? |
| Security | 15% | Proper credential handling, HITL safeguards |
| Documentation | 10% | Clear README, setup instructions, demo |

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 0.1 | 2026-01-07 | Initial configuration based on Hackathon 0 spec |
| 0.2 | TBD | Add Odoo integration details |
| 1.0 | TBD | Production-ready configuration |

---

## Notes for Future Development

### Extending Agent Skills

When developing new skills for future tiers:

1. **Follow the SKILL.md pattern** - Document inputs, outputs, and testing
2. **Maintain backward compatibility** - Don't break existing workflows
3. **Add comprehensive logging** - Every action must be auditable
4. **Implement graceful degradation** - Handle failures elegantly
5. **Document security implications** - What credentials does this skill need?

### Cloud Deployment Considerations

For Platinum tier and beyond:

1. **Infrastructure as Code** - Use Terraform/CloudFormation for reproducibility
2. **Monitoring Stack** - Prometheus + Grafana for observability
3. **Backup Strategy** - Automated daily backups with tested recovery
4. **Scaling Plan** - Horizontal scaling for increased load
5. **Cost Optimization** - Monitor and optimize cloud spend

### Multi-Agent Coordination

Future work on A2A (Agent-to-Agent) communication:

1. **Message Protocol** - Define standard message format
2. **Task Delegation** - How agents assign work to each other
3. **Conflict Resolution** - Handle competing agent actions
4. **Shared Memory** - Coordinate through vault or external store
5. **Performance Metrics** - Track individual and team agent performance

---

**Remember:** This is a living document. Update it as you build, learn, and enhance your Personal AI Employee.

*Generated for the Personal AI Employee Hackathon 0 - Building Autonomous FTEs in 2026*
