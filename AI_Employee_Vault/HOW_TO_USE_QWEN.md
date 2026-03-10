# How to Use Qwen Code with AI Employee

## Quick Guide

After running `python orchestrator.py`, you have **4 options** to process the task:

---

## Option 1: Qwen CLI (Simple Prompt)

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault

qwen "Read current_task.md and process all files in Needs_Action folder according to Company Handbook"
```

---

## Option 2: Qwen CLI (Interactive Mode)

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault

qwen -i "Read current_task.md and process all files in Needs_Action folder"
```

This will:
1. Execute the prompt
2. Keep the session open for follow-up questions

---

## Option 3: Qwen Web Interface (Recommended)

1. **Open Qwen Chat**
   - Go to: https://chat.qwen.ai/

2. **Copy Task File Content**
   ```bash
   type current_task.md
   ```
   - Select all text
   - Copy (Ctrl+C)

3. **Paste into Qwen**
   - Paste the content
   - Add: "Process this task according to the Company Handbook"
   - Send message

4. **Follow Qwen's Instructions**
   - Qwen will tell you what to do
   - It will create files, move files, update Dashboard

---

## Option 4: Manual Processing

If you don't want to use Qwen:

1. **Read the task**
   ```bash
   type current_task.md
   ```

2. **Read files in Needs_Action/**
   ```bash
   type Needs_Action\FILE_test.md
   ```

3. **Follow Company Handbook rules**
   - Open `Company_Handbook.md`
   - Follow the procedures
   - Move files to Done/ when complete
   - Update Dashboard.md manually

---

## Complete Workflow Example

### Step 1: Start Watcher
```bash
cd scripts
python filesystem_watcher.py
```

### Step 2: Drop File
```bash
echo "Please summarize this test file" > ..\Inbox\mytest.txt
```

### Step 3: Wait 10 seconds
Watcher will move file to Needs_Action/

### Step 4: Run Orchestrator
```bash
python orchestrator.py
```

**Output:**
```
[INFO] Task file created: current_task.md
[INFO] Manual trigger required - Use one of these options:
  Option 1 (Qwen CLI): qwen "Read current_task.md and process the task"
  Option 2 (Interactive): qwen -i "Read current_task.md and process the task"
  Option 3 (Web): Go to https://chat.qwen.ai/ and paste content of current_task.md
  Option 4 (Manual): Follow instructions in Company_Handbook.md
```

### Step 5: Process with Qwen

**Using Web Interface (Easiest):**

```bash
# View task file
type ..\current_task.md

# Copy the output
# Go to https://chat.qwen.ai/
# Paste and send
```

**Using CLI:**

```bash
cd ..
qwen "Read current_task.md and process all files in Needs_Action folder"
```

### Step 6: Verify Results

```bash
# Check Done folder
dir Done\

# Check Dashboard
type Dashboard.md

# Check Logs
dir Logs\
```

---

## Current Task File Format

When orchestrator creates `current_task.md`, it looks like:

```markdown
# Current Task

Process 2 pending item(s) in /Needs_Action folder
- FILE_test.md
- FILE_request.md

## Instructions

Process the following task according to the Company Handbook:

Follow these steps:
1. Read all files in /Needs_Action
2. Create a Plan.md for multi-step tasks
3. Request approval for actions requiring human review
4. Execute approved actions
5. Move completed items to /Done
6. Update Dashboard.md

Remember:
- This is Bronze Tier - draft only, no auto-send
- Always request approval for sensitive actions
- Log all decisions
```

---

## Common Commands

### View Task
```bash
type current_task.md
```

### View Files to Process
```bash
dir Needs_Action\*.md
type Needs_Action\FILE_test.md
```

### Process with Qwen CLI
```bash
qwen "Read current_task.md and process the task"
```

### Process with Qwen Interactive
```bash
qwen -i "Read current_task.md and process the task"
```

### Check Results
```bash
dir Done\
type Dashboard.md
```

---

## Troubleshooting

### "qwen" command not found

**Solution:** Use web interface at https://chat.qwen.ai/

### Qwen doesn't understand the task

**Solution:** Be more specific:
```
Read the file current_task.md in the current directory. 
Then read all .md files in the Needs_Action folder.
Process each file according to the Company Handbook rules.
Move completed files to the Done folder.
Update Dashboard.md with the activity.
```

### Files not moving

**Solution:** Manually move them:
```bash
move Needs_Action\FILE_test.md Done\
```

### Dashboard not updating

**Solution:** Manually add entry:
1. Open Dashboard.md in Obsidian
2. Add under "## Recent Activity":
   ```
   - [2026-03-01 HH:MM] Processed FILE_test.md
   ```

---

## Quick Reference

| Step | Command |
|------|---------|
| Start watcher | `python filesystem_watcher.py` |
| Run orchestrator | `python orchestrator.py` |
| View task | `type current_task.md` |
| Process (CLI) | `qwen "Read current_task.md..."` |
| Process (Web) | https://chat.qwen.ai/ |
| Check results | `dir Done\` |

---

*Generated: 2026-03-01*  
*AI Employee Bronze Tier v0.1*
