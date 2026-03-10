---
name: auto-executor
description: |
  Automatic Qwen Code execution engine. Runs every 5 minutes via Task Scheduler,
  automatically detects tasks in Needs_Action/, executes them with Qwen Code,
  and moves completed tasks to Done/. Implements Ralph Wiggum loop for
  multi-step task completion.
---

# Auto Executor Skill

Fully automatic task execution with Qwen Code integration.

## Overview

The Auto Executor transforms your AI Employee from semi-automatic to **fully autonomous**:

**Before (Manual)**:
```
Human runs: orchestrator.py → plan_generator.py → qwen "task" -y → check completion
```

**After (Automatic)**:
```
Auto Executor runs every 5 minutes:
1. Detects new files in Needs_Action/
2. Runs orchestrator automatically
3. Runs plan_generator automatically
4. Executes with Qwen Code automatically
5. Detects completion (Ralph Wiggum loop)
6. Moves files to Done/
7. Updates Dashboard.md
```

## Installation

### Step 1: Verify Script Exists

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
dir auto_executor.py
```

### Step 2: Test Auto Executor

```bash
python auto_executor.py --test
```

**Expected Output:**
```
Running Auto Executor tests...
✓ All paths exist
✓ Found 0 files to process
✓ Qwen Code found: qwen/code 0.1.0

✓ All tests completed
```

### Step 3: Test Dry Run

```bash
python auto_executor.py --dry-run --once
```

**Expected Output:**
```
2026-03-01 18:00:00 - AutoExecutor - INFO - Starting Auto Executor
2026-03-01 18:00:00 - AutoExecutor - INFO - DRY RUN MODE - No actions will be executed
2026-03-01 18:00:00 - AutoExecutor - INFO - Found 1 files to process
2026-03-01 18:00:01 - AutoExecutor - INFO - Running orchestrator...
2026-03-01 18:00:01 - AutoExecutor - INFO - [DRY RUN] Would run orchestrator.py
...
```

## Usage

### Manual Run (Testing)

```bash
# Run once and exit
cd AI_Employee_Vault/scripts
python auto_executor.py --once

# Run continuously (for testing)
python auto_executor.py

# Dry run (test without executing)
python auto_executor.py --dry-run --once
```

### Scheduled Run (Production)

Setup Windows Task Scheduler:

```bash
# Setup auto-executor task (every 5 minutes)
python task_scheduler.py --setup-auto-executor
```

Or manually in Task Scheduler:
- **Program**: `python.exe`
- **Arguments**: `auto_executor.py --once`
- **Start in**: `C:\Path\To\AI_Employee_Vault\scripts`
- **Trigger**: Every 5 minutes

## How It Works

### Execution Flow

```
┌─────────────────────────────────────────────────────────────┐
│  Auto Executor (Every 5 minutes)                            │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  1. Check Needs_Action/ for new files                       │
│     - Scan *.md files                                       │
│     - Check subfolders (email/, whatsapp/, files/)          │
│     - Skip already executed tasks                           │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  2. Run orchestrator.py                                     │
│     - Creates current_task.md                               │
│     - Prepares task for Qwen Code                           │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  3. Run plan_generator.py                                   │
│     - Analyzes task complexity                              │
│     - Creates Plan.md for complex tasks                     │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  4. Execute with Qwen Code (Ralph Wiggum Loop)              │
│     - Run: qwen "task" -y                                   │
│     - Check for TASK_COMPLETE                               │
│     - If not complete → retry (max 10 iterations)           │
│     - Wait 10 seconds between retries                       │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  5. Move Files to Done/                                     │
│     - email/* → Done/email/                                 │
│     - whatsapp/* → Done/whatsapp/                           │
│     - files/* → Done/files/                                 │
│     - tasks/* → Done/tasks/                                 │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│  6. Update Dashboard.md                                     │
│     - Add activity entry                                    │
│     - Update last_updated timestamp                         │
│     - Log completion                                        │
└─────────────────────────────────────────────────────────────┘
```

### Ralph Wiggum Loop

The Ralph Wiggum loop ensures multi-step tasks complete:

```
Iteration 1:
  → Qwen Code: "Process email and create reply"
  → Output: "Reading email... Drafting reply..."
  → No completion phrase detected
  → Retry...

Iteration 2:
  → Qwen Code: "Process email and create reply"
  → Output: "Reply sent. Moving to Done/. TASK_COMPLETE"
  → Completion phrase detected ✓
  → Task complete!
```

**Completion Detection:**
- Phrase matching: `TASK_COMPLETE`, `<promise>TASK_COMPLETE</promise>`, `task complete`
- File movement: Detects when files move from Needs_Action/ to Done/
- Max iterations: 10 (configurable)

## Configuration

### Environment Variables

```bash
# Set in .env file or system environment
AUTO_EXECUTOR_DRY_RUN=false         # true = test mode
AUTO_EXECUTOR_MAX_ITERATIONS=10     # Max Ralph loop retries
AUTO_EXECUTOR_INTERVAL=300          # Seconds between runs (5 min)
```

### Task Scheduler Integration

```bash
# Setup all scheduled tasks including auto-executor
python task_scheduler.py --setup-all
```

This creates:
- `AI_Employee_Auto_Executor` - Runs every 5 minutes

## File Templates

### Email with Agent Instructions

```markdown
---
type: email
from: client@example.com
subject: Invoice Request
received: 2026-03-01T10:00:00Z
priority: high
---

## Email Content

Hi,

Please send invoice for the completed website project.
Amount: $1,500

Thanks,
Client

## Agent Instructions

1. Reply to this email: "Thank you! Invoice will be sent today."
2. Create invoice using template in Templates/Invoice_Template.md
3. Send invoice to client@example.com
4. Move this email to Done/email/

## Notes

- This is a priority client
- Use standard invoice template
- Payment terms: Net 30
```

### File Processing Task

```markdown
---
type: file_drop
original_name: report.pdf
size: 1024000
---

## Task Description

Process this PDF report and extract key metrics.

## Agent Instructions

1. Read the PDF file
2. Extract revenue, expenses, profit
3. Create summary in Accounting/ folder
4. Update Dashboard.md with new metrics

## Notes

- Monthly report for March 2026
- Store in Accounting/Monthly_Reports/
```

## Integration with Other Skills

### Gmail Watcher + Auto Executor

```
Gmail Watcher (continuous)
    ↓
Creates: Needs_Action/email/EMAIL_*.md
    ↓
Auto Executor (every 5 min)
    ↓
Detects new email file
    ↓
Executes: "Read email, draft reply, send if approved"
    ↓
Moves to: Done/email/
```

### Plan Generator + Auto Executor

```
Plan Generator (auto-run by Auto Executor)
    ↓
Creates: Plans/PLAN_*.md (for complex tasks)
    ↓
Auto Executor reads plan
    ↓
Executes each step with Qwen Code
    ↓
Updates plan progress
    ↓
Moves to Done when all steps complete
```

### Approval Workflow + Auto Executor

```
Auto Executor detects approval needed
    ↓
Creates: Pending_Approval/APPROVAL_*.md
    ↓
Waits for human (moves to Approved/)
    ↓
Approval Processor detects approval
    ↓
Executes action (send email, post, pay)
    ↓
Moves to Done/
```

## Testing

### Test 1: Basic Execution

```bash
# Create test file
cd AI_Employee_Vault/Needs_Action
echo "Test task - please acknowledge" > test_auto.md

# Run auto executor
cd ..\scripts
python auto_executor.py --once

# Check results
cd ..
dir Done\tasks\
type Dashboard.md
```

### Test 2: Email Processing

```bash
# Create test email
cd AI_Employee_Vault/Needs_Action/email
cat > EMAIL_test.md << EOF
---
type: email
from: test@example.com
subject: Test Email
---

## Content
Please reply to this test email.

## Agent Instructions
Draft a reply: "This is an automated test reply."
EOF

# Run auto executor
cd ..\..\scripts
python auto_executor.py --once

# Check results
cd ..
dir Done\email\
```

### Test 3: Ralph Wiggum Loop

```bash
# Create complex task
cd AI_Employee_Vault/Needs_Action
cat > COMPLEX_multi_step.md << EOF
---
type: complex_task
steps: 5
---

## Task
Complete this multi-step task:
1. Read this file
2. Create a summary
3. Save to Briefings/
4. Update Dashboard
5. Move to Done

## Agent Instructions
Execute all 5 steps and output TASK_COMPLETE when done.
EOF

# Run auto executor (watch iterations)
python auto_executor.py --once

# Check Plans folder for created plan
cd ..
dir Plans\
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Qwen Code not found | Add to PATH: `set PATH=%PATH%;%LOCALAPPDATA%\Programs\Qwen Code\` |
| Tasks not executing | Check Task Scheduler is enabled |
| Ralph loop infinite | Check task has clear completion criteria |
| Files not moving to Done | Check file permissions |
| Dashboard not updating | Verify Dashboard.md exists |

### Debug Mode

```bash
# Enable debug logging
python auto_executor.py --verbose --once

# Check logs
type Logs\auto_executor.log
```

## Best Practices

### Task Design

1. **Clear Instructions**: Always include `## Agent Instructions` section
2. **Completion Criteria**: Specify what "done" looks like
3. **One Task Per File**: Don't combine unrelated tasks
4. **Priority Marking**: Use `priority: high` for urgent tasks

### Ralph Loop Tuning

- **Max Iterations**: Start with 10, reduce if tasks are simple
- **Wait Time**: 10 seconds between retries (adjust if needed)
- **Completion Phrases**: Add custom phrases for your workflows

### Monitoring

- **Check Logs Daily**: `type Logs\auto_executor.log`
- **Review Dashboard**: Check "Recent Activity" section
- **Audit Executed Tasks**: `type cache\executed_tasks.json`

## Example Output

### Successful Execution

```
2026-03-01 18:00:00 - AutoExecutor - INFO - Starting Auto Executor
2026-03-01 18:00:00 - AutoExecutor - INFO - Found 1 files to process
2026-03-01 18:00:01 - AutoExecutor - INFO - Running orchestrator...
2026-03-01 18:00:02 - AutoExecutor - INFO - Orchestrator completed successfully
2026-03-01 18:00:03 - AutoExecutor - INFO - Running plan generator...
2026-03-01 18:00:04 - AutoExecutor - INFO - Plan generator completed successfully
2026-03-01 18:00:05 - AutoExecutor - INFO - Task description: Process email EMAIL_test.md...
2026-03-01 18:00:05 - AutoExecutor - INFO - Starting Ralph Wiggum loop...
2026-03-01 18:00:05 - AutoExecutor - INFO - === Iteration 1/10 ===
2026-03-01 18:00:06 - AutoExecutor - INFO - Executing with Qwen Code (iteration 1/10)
2026-03-01 18:01:06 - AutoExecutor - INFO - Qwen Code completed task successfully
2026-03-01 18:01:06 - AutoExecutor - INFO - Task completed in iteration 1
2026-03-01 18:01:07 - AutoExecutor - INFO - Moved EMAIL_test.md to Done/
2026-03-01 18:01:07 - AutoExecutor - INFO - Dashboard updated
2026-03-01 18:01:07 - AutoExecutor - INFO - === Auto Executor Complete ===
```

### Ralph Loop Multiple Iterations

```
2026-03-01 18:05:00 - AutoExecutor - INFO - === Iteration 1/10 ===
2026-03-01 18:05:30 - AutoExecutor - WARNING - Qwen Code ran but didn't indicate completion
2026-03-01 18:05:30 - AutoExecutor - INFO - Waiting 10 seconds before retry...
2026-03-01 18:05:40 - AutoExecutor - INFO - === Iteration 2/10 ===
2026-03-01 18:06:10 - AutoExecutor - INFO - Qwen Code completed task successfully
2026-03-01 18:06:10 - AutoExecutor - INFO - Task completed in iteration 2
```

## Related Skills

- `orchestrator` - Task orchestration
- `plan-generator` - Plan creation
- `approval-workflow` - Approval handling
- `gmail-watcher` - Email input
- `task-scheduler` - Scheduling

---

*Auto Executor Skill - Enables Full 24/7 Automation*
*Silver Tier Enhancement - v0.1*
