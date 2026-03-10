---
name: task-scheduler
description: |
  Windows Task Scheduler integration for automated AI Employee operations.
  Schedules and manages recurring tasks like daily briefings, orchestrator runs,
  watcher health checks, and weekly audits. Provides both GUI and command-line
  task management.
---

# Task Scheduler Skill

Windows Task Scheduler integration for automated AI Employee operations.

## Overview

This skill enables the AI Employee to run on a schedule without manual intervention:
- Orchestrator runs every 5 minutes
- Daily briefing at 8:00 AM
- Weekly audit on Sunday at 10:00 PM
- Monthly review on 1st of each month
- Health checks every hour

## Prerequisites

1. Windows OS (Task Scheduler built-in)
2. Python 3.13+ installed
3. AI Employee vault setup
4. Administrator privileges (for task creation)

## Usage

### Setup All Scheduled Tasks

```bash
# Navigate to scripts folder
cd AI_Employee_Vault/scripts

# Setup all scheduled tasks
python task_scheduler.py --setup-all
```

### Setup Individual Tasks

```bash
# Setup orchestrator (every 5 minutes)
python task_scheduler.py --setup-orchestrator

# Setup daily briefing (8:00 AM)
python task_scheduler.py --setup-daily-briefing

# Setup weekly audit (Sunday 10:00 PM)
python task_scheduler.py --setup-weekly-audit

# Setup health check (every hour)
python task_scheduler.py --setup-health-check
```

### View Scheduled Tasks

```bash
# List all AI Employee tasks
python task_scheduler.py --list

# View specific task
python task_scheduler.py --view-task "AI_Employee_Orchestrator"
```

### Manage Tasks

```bash
# Run task manually
python task_scheduler.py --run-task "AI_Employee_Orchestrator"

# Disable task
python task_scheduler.py --disable-task "AI_Employee_Orchestrator"

# Enable task
python task_scheduler.py --enable-task "AI_Employee_Orchestrator"

# Delete task
python task_scheduler.py --delete-task "AI_Employee_Orchestrator"
```

## Scheduled Tasks

### 1. Orchestrator (Every 5 Minutes)

Continuously processes incoming items:

| Setting | Value |
|---------|-------|
| Frequency | Every 5 minutes |
| Trigger | At startup + every 5 min |
| Action | `python orchestrator.py` |
| Priority | High |

### 2. Daily Briefing (8:00 AM)

Generates morning CEO briefing:

| Setting | Value |
|---------|-------|
| Frequency | Daily |
| Time | 8:00 AM |
| Action | `python daily_briefing.py` |
| Priority | Normal |

### 3. Weekly Audit (Sunday 10:00 PM)

Weekly business and accounting audit:

| Setting | Value |
|---------|-------|
| Frequency | Weekly |
| Day/Time | Sunday 10:00 PM |
| Action | `python weekly_audit.py` |
| Priority | Normal |

### 4. Monthly Review (1st of Month, 9:00 AM)

Monthly business review:

| Setting | Value |
|---------|-------|
| Frequency | Monthly |
| Day/Time | 1st of month, 9:00 AM |
| Action | `python monthly_review.py` |
| Priority | Normal |

### 5. Health Check (Every Hour)

Monitors watcher health:

| Setting | Value |
|---------|-------|
| Frequency | Every hour |
| Action | `python health_check.py` |
| Priority | Low |

### 6. Gmail Watcher (Continuous)

Monitors Gmail (separate process):

| Setting | Value |
|---------|-------|
| Frequency | At startup |
| Action | `python gmail_watcher.py` |
| Priority | High |

### 7. Approval Processor (Continuous)

Processes approvals (separate process):

| Setting | Value |
|---------|-------|
| Frequency | At startup |
| Action | `python approval_processor.py` |
| Priority | High |

## Task Configuration

### XML Task Definition

Tasks are defined in XML format for Windows Task Scheduler:

```xml
<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2">
  <RegistrationInfo>
    <Description>AI Employee Orchestrator - Runs every 5 minutes</Description>
  </RegistrationInfo>
  <Triggers>
    <TimeTrigger>
      <Repetition>
        <Interval>PT5M</Interval>
      </Repetition>
      <StartBoundary>2026-03-01T00:00:00</StartBoundary>
    </TimeTrigger>
  </Triggers>
  <Actions>
    <Exec>
      <Command>python</Command>
      <Arguments>orchestrator.py</Arguments>
      <WorkingDirectory>C:\Path\To\scripts</WorkingDirectory>
    </Exec>
  </Actions>
</Task>
```

## Installation

### Quick Setup

```bash
# One command to setup all tasks
python task_scheduler.py --setup-all
```

This will:
1. Create all scheduled tasks
2. Set appropriate triggers
3. Configure working directories
4. Enable all tasks
5. Run initial test

### Manual Setup

Create tasks one by one:

```bash
python task_scheduler.py --setup-orchestrator
python task_scheduler.py --setup-daily-briefing
python task_scheduler.py --setup-weekly-audit
```

## Verification

### Check Task Status

```bash
# List all tasks
python task_scheduler.py --list
```

Expected output:
```
AI Employee Scheduled Tasks:
┌─────────────────────────────┬────────────┬──────────┬─────────┐
│ Task Name                   │ Status     │ Last Run │ Next Run│
├─────────────────────────────┼────────────┼──────────┼─────────┤
│ AI_Employee_Orchestrator    │ Ready      │ 10:30 AM │ 10:35 AM│
│ AI_Employee_Daily_Briefing  │ Ready      │ Yesterday│ 8:00 AM │
│ AI_Employee_Weekly_Audit    │ Ready      │ Last Sun │ Sunday  │
│ AI_Employee_Health_Check    │ Ready      │ 10:00 AM │ 11:00 AM│
└─────────────────────────────┴────────────┴──────────┴─────────┘
```

### Test Task Execution

```bash
# Run orchestrator manually
python task_scheduler.py --run-task "AI_Employee_Orchestrator"
```

### View Task History

```bash
# View task execution history
python task_scheduler.py --history "AI_Employee_Orchestrator"
```

## Troubleshooting

### Task Not Running

1. **Check task status:**
   ```bash
   python task_scheduler.py --list
   ```

2. **View task details:**
   ```bash
   python task_scheduler.py --view-task "AI_Employee_Orchestrator"
   ```

3. **Check Task Scheduler GUI:**
   - Open: `taskschd.msc`
   - Navigate to: Task Scheduler Library > AI_Employee

4. **View task history:**
   ```bash
   python task_scheduler.py --history "AI_Employee_Orchestrator"
   ```

### Python Not Found

Error: "The system cannot find the file specified."

**Solution:**
1. Find Python path: `where python`
2. Update task with correct path:
   ```bash
   python task_scheduler.py --update-task "AI_Employee_Orchestrator" --python-path "C:\Path\To\python.exe"
   ```

### Permission Denied

Error: "Access is denied."

**Solution:**
1. Run as Administrator
2. Right-click Command Prompt > Run as Administrator
3. Re-run setup command

### Task Runs But Script Fails

1. **Check working directory:**
   ```bash
   python task_scheduler.py --view-task "AI_Employee_Orchestrator"
   ```

2. **Check script exists:**
   ```bash
   dir scripts\orchestrator.py
   ```

3. **Test script manually:**
   ```bash
   cd scripts
   python orchestrator.py
   ```

## Advanced Configuration

### Custom Schedule

Create custom scheduled task:

```bash
python task_scheduler.py --create-task \
  --name "AI_Employee_Custom" \
  --script "custom_script.py" \
  --schedule "0 9 * * 1-5"  # 9 AM, Monday-Friday
```

### Task with Arguments

```bash
python task_scheduler.py --setup-orchestrator \
  --arguments "--verbose --log-file orchestrator.log"
```

### Run as Different User

```bash
python task_scheduler.py --setup-orchestrator \
  --user "DOMAIN\Username" \
  --password-file "secure_password.txt"
```

### Email Notifications

Configure email on task failure:

```bash
python task_scheduler.py --configure-notifications \
  --email "admin@example.com" \
  --on-failure
```

## Best Practices

### Task Scheduling

- **Orchestrator**: Every 5 minutes (balance responsiveness vs. resource usage)
- **Briefings**: Early morning (before work starts)
- **Audits**: Weekend/Off-hours (non-intrusive)
- **Health Checks**: Hourly (catch issues early)

### Resource Management

- Set appropriate CPU priority
- Configure idle-time execution for heavy tasks
- Limit concurrent task execution
- Monitor memory usage

### Security

- Run with least privileges
- Store credentials securely
- Use service accounts for production
- Audit task execution logs

### Monitoring

- Review task history weekly
- Set up failure notifications
- Monitor task duration trends
- Alert on missed executions

## Example Output

### Setup All Tasks

```
Setting up AI Employee Scheduled Tasks...

[1/7] Creating Orchestrator task... ✓
[2/7] Creating Daily Briefing task... ✓
[3/7] Creating Weekly Audit task... ✓
[4/7] Creating Monthly Review task... ✓
[5/7] Creating Health Check task... ✓
[6/7] Creating Gmail Watcher task... ✓
[7/7] Creating Approval Processor task... ✓

All tasks created successfully!

Run 'python task_scheduler.py --list' to view status.
```

### List Tasks

```
AI Employee Scheduled Tasks:

Task Name                  Status    Last Run           Next Run
─────────────────────────────────────────────────────────────────
Orchestrator              Ready     2026-03-01 10:30   2026-03-01 10:35
Daily Briefing            Ready     2026-03-01 08:00   2026-03-02 08:00
Weekly Audit              Ready     2026-02-26 22:00   2026-03-05 22:00
Monthly Review            Ready     2026-03-01 09:00   2026-04-01 09:00
Health Check              Ready     2026-03-01 10:00   2026-03-01 11:00
```

## Related Skills

- `orchestrator` - Main task orchestration
- `gmail-watcher` - Gmail monitoring
- `approval-workflow` - Approval processing
- `plan-generator` - Plan creation

## Windows Task Scheduler Commands

### Open Task Scheduler GUI
```
taskschd.msc
```

### Export Task
```bash
python task_scheduler.py --export-task "AI_Employee_Orchestrator" --output task.xml
```

### Import Task
```bash
python task_scheduler.py --import-task --input task.xml
```

### Backup All Tasks
```bash
python task_scheduler.py --backup-all --output backup_folder/
```

---

*Silver Tier Skill - Windows Task Scheduler Integration*
*Enables automated, scheduled AI Employee operations*
