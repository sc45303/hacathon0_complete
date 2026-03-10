# Using Qwen Code with AI Employee

## Overview

This AI Employee system is now configured to use **Qwen Code** instead of Claude Code.

---

## What is Qwen Code?

Qwen Code is an AI-powered coding assistant by Alibaba that can:
- Read and process files
- Execute multi-step tasks
- Write code and documentation
- Automate workflows
- Use Agent Skills

---

## How to Use Qwen Code

### Option 1: Qwen Code CLI (If Available)

If you have Qwen Code command-line interface:

```bash
# Navigate to vault
cd AI_Employee_Vault

# Process tasks with Qwen Code
qwen "Read current_task.md and process all files in Needs_Action folder"
```

---

### Option 2: Qwen Web Interface (Recommended)

1. **Open Qwen Code**
   - Go to: [Qwen Chat](https://chat.qwen.ai/)
   - Or use your local Qwen Code installation

2. **Copy Task File Content**
   ```bash
   # View the task file
   type current_task.md
   ```

3. **Paste into Qwen**
   - Copy the content of `current_task.md`
   - Paste into Qwen Code chat
   - Add instruction: "Process this task according to the Company Handbook"

4. **Copy Qwen's Response**
   - Qwen will process the files
   - Follow its instructions
   - It will tell you what files to create/move/update

---

### Option 3: Manual File Processing (No Qwen Code Required)

If you don't have Qwen Code CLI, you can manually process files:

1. **Read files in Needs_Action/**
   ```bash
   type Needs_Action\FILE_test.md
   ```

2. **Decide what to do**
   - Read the file content
   - Determine the task type
   - Create appropriate response

3. **Create Plan.md (if multi-step)**
   ```bash
   copy Templates\Plan_Template.md Plans\PLAN_mytask.md
   ```

4. **Execute the task**
   - Follow the plan
   - Move files to Done/ when complete
   - Update Dashboard.md

5. **Log the action**
   - Add entry to Logs/YYYY-MM-DD.json

---

## After Running Orchestrator

When you run `python orchestrator.py`, it creates `current_task.md`. Here's what to do:

### Step 1: View Task File

```bash
type current_task.md
```

**Example content:**
```markdown
# Current Task

Process 3 pending item(s) in /Needs_Action folder
- FILE_test.md
- FILE_request.md
- FILE_invoice.md

## Instructions

Process the following task according to the Company Handbook:
...
```

### Step 2: Process with Qwen Code

**If you have Qwen Code CLI:**
```bash
qwen --prompt-file current_task.md
```

**If using web interface:**
1. Copy content of `current_task.md`
2. Go to https://chat.qwen.ai/
3. Paste and ask Qwen to process

**If processing manually:**
1. Read each file in Needs_Action/
2. Follow instructions in Company_Handbook.md
3. Move completed files to Done/

### Step 3: Verify Results

After Qwen processes the task:

```bash
# Check Done folder has processed files
dir Done\

# Check Dashboard was updated
type Dashboard.md

# Check logs were created
dir Logs\
```

---

## Qwen Code Agent Skills

The AI Employee uses these Agent Skills (documented in `skills/SKILL.md`):

| Skill | What It Does |
|-------|-------------|
| `read_vault_file` | Read any file from the vault |
| `write_vault_file` | Create or update files |
| `move_vault_file` | Move files between folders |
| `list_vault_folder` | List folder contents |
| `create_action_plan` | Create execution plans |
| `request_human_approval` | Request approval for actions |
| `update_dashboard` | Update Dashboard.md |
| `log_action` | Create audit log entries |
| `generate_invoice` | Create invoices |

When using Qwen Code, reference these skills:

```
Please use the following skills to complete this task:
- read_vault_file to read files
- write_vault_file to create files
- move_vault_file to move completed items
- update_dashboard to record activity
- log_action to audit the process
```

---

## Common Commands

### Start the System

```bash
# Terminal 1: Start watcher
cd scripts
python filesystem_watcher.py

# Terminal 2: Drop file in Inbox
echo "Test" > ..\Inbox\test.txt

# Wait 10 seconds for watcher to process

# Terminal 2: Run orchestrator
python orchestrator.py

# Terminal 2: Process with Qwen
qwen --prompt-file ..\current_task.md
# OR manually follow instructions in current_task.md
```

---

## Troubleshooting

### Qwen Code Not Available

**Problem:** Don't have Qwen Code CLI installed

**Solution:** Use manual processing:
1. Read files in Needs_Action/
2. Follow Company_Handbook.md rules
3. Move files to Done/ manually
4. Update Dashboard.md manually

### Task Not Processing

**Problem:** current_task.md created but nothing happens

**Solution:**
1. You must manually trigger Qwen or process files
2. Orchestrator only creates the task file
3. Read current_task.md and follow instructions

### Files Not Moving

**Problem:** Files stay in Needs_Action/

**Solution:**
1. After processing, manually move files:
   ```bash
   move Needs_Action\FILE_test.md Done\
   ```
2. Update Dashboard.md with activity
3. Log the action in Logs/

---

## Workflow Summary

```
┌─────────────────────────────────────────────────────────┐
│  1. FILE SYSTEM WATCHER                                 │
│  - Watches Inbox/                                       │
│  - Moves files to Needs_Action/                         │
│  - Creates FILE_<name>.md                               │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│  2. ORCHESTRATOR                                        │
│  - Scans Needs_Action/                                  │
│  - Creates current_task.md                              │
│  - Updates Dashboard.md                                 │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│  3. QWEN CODE (Manual Trigger)                          │
│  Option A: qwen --prompt-file current_task.md           │
│  Option B: Web interface at chat.qwen.ai                │
│  Option C: Manual processing following handbook         │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│  4. OUTPUT                                              │
│  - Files moved to Done/                                 │
│  - Dashboard.md updated                                 │
│  - Logs created                                         │
│  - Plans created (if multi-step)                        │
└─────────────────────────────────────────────────────────┘
```

---

## Quick Reference

| Action | Command |
|--------|---------|
| Start watcher | `python filesystem_watcher.py` |
| Run orchestrator | `python orchestrator.py` |
| Process with Qwen CLI | `qwen --prompt-file current_task.md` |
| Process manually | Follow Company_Handbook.md |
| View task | `type current_task.md` |
| Move file to Done | `move Needs_Action\FILE_x.md Done\` |
| Update Dashboard | Edit Dashboard.md manually |
| View logs | `type Logs\YYYY-MM-DD.json` |

---

## Next Steps

1. **Run orchestrator** - Creates current_task.md
2. **Process with Qwen** - Use CLI or web interface
3. **Verify results** - Check Done/, Dashboard, Logs
4. **Repeat** - Drop more files in Inbox/

---

*Generated: 2026-03-01*  
*AI Employee Bronze Tier v0.1*  
*Configured for Qwen Code*
