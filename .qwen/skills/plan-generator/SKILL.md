---
name: plan-generator
description: |
  Claude/Qwen reasoning loop that creates Plan.md files for multi-step tasks.
  Analyzes incoming tasks, breaks them down into actionable steps, estimates
  timeframes, and tracks progress. Enables autonomous multi-step task completion
  with human visibility into the execution plan.
---

# Plan Generator Skill

AI reasoning loop that creates structured execution plans for multi-step tasks.

## Overview

This skill enables the AI Employee to:
1. Analyze complex tasks in Needs_Action/
2. Break them down into sequential steps
3. Estimate timeframes and dependencies
4. Track progress through completion
5. Adapt plans when obstacles arise

## Usage

### Generate Plan for Task

```bash
# Navigate to scripts folder
cd AI_Employee_Vault/scripts

# Generate plan for all pending tasks
python plan_generator.py
```

### Generate Plan for Specific File

```bash
# Generate plan for specific file
python plan_generator.py --file Needs_Action/EMAIL_12345.md
```

### Update Plan Progress

```bash
# Update progress on existing plan
python plan_generator.py --update-plan Plans/PLAN_20260301_103000.md
```

## How It Works

### 1. Task Detection

Plan Generator scans Needs_Action/ for files that need planning:

```
Needs_Action/
├── EMAIL_12345.md          ← Complex task detected
├── WA_67890.md             ← Simple task (no plan needed)
└── FILE_invoice.pdf        ← Needs processing plan
```

### 2. Task Analysis

AI analyzes each task for:
- **Complexity**: Simple (no plan) vs Complex (needs plan)
- **Dependencies**: What must happen first
- **Resources needed**: Files, credentials, approvals
- **Estimated steps**: How many actions required

### 3. Plan Creation

For complex tasks, creates Plan.md:

```markdown
---
type: execution_plan
task: Process client invoice request
created: 2026-03-01T10:30:00Z
status: in_progress
priority: high
estimated_duration: 30 minutes
---

# Execution Plan: Process Client Invoice Request

## Task Summary

**Source**: Needs_Action/EMAIL_12345.md
**Type**: Invoice Generation
**Priority**: High
**Estimated Duration**: 30 minutes

## Steps

### Step 1: Review Email Requirements
- [ ] Read email content
- [ ] Identify invoice details (amount, services, client)
- [ ] Check for special requirements
- **Status**: ⏳ Pending
- **Estimated**: 5 minutes

### Step 2: Gather Client Information
- [ ] Look up client in CRM/database
- [ ] Verify billing address
- [ ] Check payment terms
- **Status**: ⏳ Pending
- **Estimated**: 5 minutes
- **Dependencies**: Step 1

### Step 3: Create Invoice
- [ ] Use invoice template
- [ ] Fill in client details
- [ ] Add line items
- [ ] Calculate totals
- **Status**: ⏳ Pending
- **Estimated**: 10 minutes
- **Dependencies**: Step 1, Step 2

### Step 4: Review and Approval
- [ ] Self-review invoice
- [ ] Create approval file if > $500
- [ ] Queue for sending
- **Status**: ⏳ Pending
- **Estimated**: 5 minutes
- **Dependencies**: Step 3

### Step 5: Send and Archive
- [ ] Send invoice to client
- [ ] Move email to Done/
- [ ] Log action
- **Status**: ⏳ Pending
- **Estimated**: 5 minutes
- **Dependencies**: Step 4

## Progress

- **Total Steps**: 5
- **Completed**: 0
- **In Progress**: 0
- **Pending**: 5
- **Progress**: 0%

## Notes

_Add any notes or obstacles here_

## History

- [2026-03-01 10:30:00] Plan created
```

### 4. Execution Tracking

As AI works through steps:
- Updates step status: ⏳ Pending → 🔄 In Progress → ✅ Complete
- Logs timestamps
- Records obstacles
- Adjusts estimates

### 5. Plan Completion

When all steps complete:
- Status → `completed`
- File moved to `Done/plans/`
- Summary statistics recorded

## Plan Templates

### Simple Task Template

For tasks requiring 1-2 steps:

```markdown
---
type: simple_task
task: Reply to client email
created: 2026-03-01T10:30:00Z
status: pending
---

## Task

Reply to client inquiry about pricing.

## Steps

- [ ] Draft reply
- [ ] Send email

## Notes

_Quick task, no detailed plan needed_
```

### Complex Task Template

For multi-step tasks (see example above).

### Approval Required Template

For tasks needing human approval:

```markdown
---
type: execution_plan
requires_approval: true
approval_type: payment
approval_amount: 500.00
---

## Approval Required

This plan requires human approval before executing Step 3.

**Action**: Move to Pending_Approval/ when ready
```

## Complexity Thresholds

| Criteria | Simple (No Plan) | Complex (Plan Required) |
|----------|------------------|------------------------|
| Steps | 1-2 | 3+ |
| Dependencies | None | Multiple |
| Approvals | Not needed | Required |
| Time | < 5 minutes | > 10 minutes |
| Risk | Low | Medium/High |

## File Locations

| Location | Purpose |
|----------|---------|
| `Needs_Action/` | Tasks awaiting planning |
| `Plans/` | Active execution plans |
| `Done/plans/` | Completed plans archive |
| `Logs/plan_generator.log` | Activity logs |

## Integration with Qwen Code

Plan Generator works with Qwen Code:

```
┌─────────────────┐
│  Task in        │
│  Needs_Action/  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Plan Generator │
│  Analyzes Task  │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌─────────┐ ┌──────────┐
│ Simple  │ │ Complex  │
│ Task    │ │ Task     │
└────┬────┘ └────┬─────┘
     │           │
     │           ▼
     │    ┌──────────────┐
     │    │ Create       │
     │    │ Plan.md      │
     │    └──────┬───────┘
     │           │
     │           ▼
     │    ┌──────────────┐
     │    │ Qwen Code    │
     │    │ Executes     │
     │    └──────┬───────┘
     │           │
     ▼           ▼
┌─────────────────┐
│  Done/          │
└─────────────────┘
```

## Error Handling

| Error | Solution |
|-------|----------|
| Can't parse task | Manual review required |
| Missing information | AI requests clarification |
| Step fails | Mark failed, create recovery plan |
| Timeout | Escalate to human |

## Testing

```bash
# Test plan generation
python plan_generator.py --test

# Generate sample plan
python plan_generator.py --generate-sample
```

## Best Practices

### For AI Agents

1. **Always check for existing plan** before starting task
2. **Update progress** after each step
3. **Log obstacles** immediately
4. **Mark complete** when done
5. **Archive properly** in Done/plans/

### For Humans

1. **Review plans** in Plans/ folder
2. **Check progress** on long-running tasks
3. **Intervene** if stuck > 1 hour
4. **Archive old plans** monthly

## Example Output

```
[2026-03-01 10:30:15] INFO: Starting Plan Generator
[2026-03-01 10:30:16] INFO: Scanning Needs_Action/...
[2026-03-01 10:30:17] INFO: Found 3 tasks
[2026-03-01 10:30:18] INFO: EMAIL_12345.md - Complex task detected
[2026-03-01 10:30:19] INFO: Creating execution plan...
[2026-03-01 10:30:20] INFO: Plan created: Plans/PLAN_20260301_103000.md
[2026-03-01 10:30:21] INFO: WA_67890.md - Simple task (no plan needed)
[2026-03-01 10:30:22] INFO: FILE_invoice.pdf - Complex task detected
[2026-03-01 10:30:23] INFO: Creating execution plan...
[2026-03-01 10:30:24] INFO: Plan created: Plans/PLAN_20260301_103024.md
[2026-03-01 10:30:25] INFO: Plan generation complete: 2 plans created
```

## Related Skills

- `approval-workflow` - Handle approval requests in plans
- `task-scheduler` - Schedule plan execution
- `browsing-with-playwright` - Execute web-based plan steps
- `gmail-watcher` - Create plans from email tasks

## Plan Status Values

| Status | Meaning |
|--------|---------|
| `pending` | Plan created, not started |
| `in_progress` | Currently executing |
| `blocked` | Waiting on dependency/approval |
| `completed` | All steps done |
| `cancelled` | Plan abandoned |
| `failed` | Critical error occurred |

## Step Status Values

| Symbol | Status | Meaning |
|--------|--------|---------|
| ⏳ | `pending` | Not started |
| 🔄 | `in_progress` | Currently working |
| ✅ | `complete` | Done |
| ❌ | `failed` | Error occurred |
| ⏸️ | `skipped` | Not needed |

## Troubleshooting

### Plans not being created
1. Check task complexity threshold
2. Verify Needs_Action/ path
3. Check logs for errors

### Progress not updating
1. Ensure AI is executing steps
2. Check step status values
3. Verify file write permissions

### Plans stuck in progress
1. Review plan for blocked steps
2. Check for missing dependencies
3. Consider manual intervention

---

*Silver Tier Skill - AI Reasoning Loop for Plan Creation*
*Enables autonomous multi-step task execution with visibility*
