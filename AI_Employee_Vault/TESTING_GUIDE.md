# Testing Guide - Bronze Tier

Quick guide to test your AI Employee Bronze Tier setup.

---

## Quick Test (5 minutes)

### Step 1: Run Automated Test Suite

```bash
cd AI_Employee_Vault
python scripts/test_bronze_tier.py .
```

This will test:
- ✅ All folders exist
- ✅ All required files exist
- ✅ Python scripts have valid syntax
- ✅ File read/write works
- ✅ Watcher simulation works
- ✅ Orchestrator can be imported
- ✅ Markdown content is valid

**Expected Output:** `🎉 ALL TESTS PASSED! Bronze Tier is ready!`

---

## Manual Testing (10 minutes)

### Step 1: Open Vault in Obsidian

1. Open Obsidian
2. Click "Open folder as vault"
3. Select `AI_Employee_Vault` folder
4. Verify you can see all folders and files

### Step 2: Test File System Watcher

**Terminal 1 (Start Watcher):**
```bash
cd AI_Employee_Vault/scripts
python filesystem_watcher.py ..
```

You should see:
```
2026-02-28 10:00:00 - FileSystemWatcher - INFO - FileSystemWatcher initialized
2026-02-28 10:00:00 - FileSystemWatcher - INFO - Watching: ..\Inbox
2026-02-28 10:00:00 - FileSystemWatcher - INFO - Starting FileSystemWatcher (interval: 10s)
```

**Terminal 2 (Drop Test File):**
```bash
cd AI_Employee_Vault
echo "This is a test request. Please process this file." > Inbox/test_request.txt
```

**Watch Terminal 1** - You should see within 10 seconds:
```
2026-02-28 10:00:10 - FileSystemWatcher - INFO - Created action file: FILE_test_request.md
```

**Verify:**
- Check `Needs_Action/` folder
- You should see `test_request.txt` and `FILE_test_request.md`

### Step 3: Test Orchestrator

```bash
cd AI_Employee_Vault/scripts
python orchestrator.py ..
```

You should see:
```
2026-02-28 10:01:00 - Orchestrator - INFO - Orchestrator initialized
2026-02-28 10:01:00 - Orchestrator - INFO - Running orchestration cycle
2026-02-28 10:01:00 - Orchestrator - INFO - Found 1 pending item(s)
2026-02-28 10:01:00 - Orchestrator - INFO - Task file created: current_task.md
```

**Verify:**
- Check `AI_Employee_Vault/` root
- You should see `current_task.md` created

### Step 4: Test Claude Code Integration

```bash
cd AI_Employee_Vault
claude "Read the current_task.md file and process all items in Needs_Action folder according to the Company Handbook"
```

Claude should:
1. Read the task file
2. Read files in Needs_Action
3. Create a Plan.md if multi-step
4. Process the request
5. Move completed items to Done/
6. Update Dashboard.md
7. Log actions in Logs/

### Step 5: Verify Results

**Check Dashboard.md in Obsidian:**
- Open Dashboard.md
- You should see new activity under "Recent Activity"

**Check Logs/ folder:**
- Open Logs/YYYY-MM-DD.json
- You should see logged actions

**Check Done/ folder:**
- Processed files should be moved here

---

## Component Tests

### Test File System Watcher Only

```bash
cd AI_Employee_Vault/scripts

# Start watcher
python filesystem_watcher.py ..

# In another terminal, drop multiple files
echo "Test 1" > ../Inbox/file1.txt
echo "Test 2" > ../Inbox/file2.txt
echo "Test 3" > ../Inbox/file3.txt

# Watch them get processed within 10 seconds
```

### Test Orchestrator Only

```bash
# Create a test file manually in Needs_Action
echo "Test task" > AI_Employee_Vault/Needs_Action/FILE_manual_test.md

# Run orchestrator once
cd AI_Employee_Vault/scripts
python orchestrator.py ..

# Check for current_task.md in vault root
```

### Test Agent Skills

Open Claude Code and test each skill:

```bash
cd AI_Employee_Vault

# Test 1: List folder
claude "List all files in Needs_Action folder using list_vault_folder skill"

# Test 2: Read file
claude "Read the file Needs_Action/FILE_manual_test.md using read_vault_file skill"

# Test 3: Write file
claude "Create a new file Plans/PLAN_test.md with content '# Test Plan' using write_vault_file skill"

# Test 4: Move file
claude "Move Plans/PLAN_test.md to Done/PLAN_test.md using move_vault_file skill"

# Test 5: Update dashboard
claude "Update Dashboard.md Recent Activity with 'Test completed' using update_dashboard skill"

# Test 6: Log action
claude "Log action 'test_completed' with details 'Testing Agent Skills' status 'success' using log_action skill"
```

---

## Troubleshooting

### Watcher Not Working

**Problem:** Files not moving from Inbox to Needs_Action

**Solutions:**
1. Check watcher is running: Look for log output
2. Check logs: `cat logs/filesystem_watcher.log`
3. Verify Inbox folder path is correct
4. Restart watcher script
5. Check folder permissions

### Orchestrator Not Creating Tasks

**Problem:** No current_task.md created

**Solutions:**
1. Check Needs_Action has .md files
2. Run with verbose: `python orchestrator.py .. --verbose`
3. Check logs: `cat logs/orchestrator.log`
4. Verify vault path is correct

### Claude Code Not Working

**Problem:** Claude doesn't process files

**Solutions:**
1. Check Claude is installed: `claude --version`
2. Verify current_task.md exists
3. Manually prompt Claude with the task
4. Check Company_Handbook.md exists

### Python Errors

**Problem:** Syntax errors or import errors

**Solutions:**
1. Check Python version: `python --version` (need 3.13+)
2. Run test suite: `python scripts/test_bronze_tier.py .`
3. Check file encoding (should be UTF-8)
4. Reinstall Python if needed

---

## Test Checklist

Use this checklist to verify everything works:

### Automated Tests
- [ ] Run `python scripts/test_bronze_tier.py .`
- [ ] All tests pass

### Manual Tests
- [ ] Open vault in Obsidian
- [ ] All folders visible
- [ ] All files readable

### Watcher Test
- [ ] Start filesystem_watcher.py
- [ ] Drop file in Inbox/
- [ ] File moves to Needs_Action/ within 10 seconds
- [ ] Metadata file created

### Orchestrator Test
- [ ] Run orchestrator.py
- [ ] current_task.md created
- [ ] Logs updated

### Claude Code Test
- [ ] Claude reads task file
- [ ] Claude processes Needs_Action items
- [ ] Plan.md created (if multi-step)
- [ ] Files moved to Done/
- [ ] Dashboard.md updated
- [ ] Logs created

### Agent Skills Test
- [ ] read_vault_file works
- [ ] write_vault_file works
- [ ] move_vault_file works
- [ ] list_vault_folder works
- [ ] create_action_plan works
- [ ] request_human_approval works
- [ ] update_dashboard works
- [ ] log_action works
- [ ] generate_invoice works

---

## Expected Behavior

### When Everything Works

1. **Drop file in Inbox/** → Watcher moves to Needs_Action/ + creates metadata
2. **Run Orchestrator** → Creates current_task.md with task description
3. **Trigger Claude** → Processes files, creates plans, requests approvals
4. **Human approves** → Move file from Pending_Approval/ to Approved/
5. **Claude executes** → Moves to Done/, updates Dashboard, logs action

### Sample Flow

```
1. User drops invoice_request.txt in Inbox/
2. Watcher moves to Needs_Action/invoice_request.txt
3. Watcher creates Needs_Action/FILE_invoice_request.md
4. Orchestrator creates current_task.md
5. Claude reads task, creates Plans/PLAN_invoice.md
6. Claude generates invoice in Invoices/
7. Claude creates Pending_Approval/EMAIL_invoice.md
8. Human moves to Approved/
9. Claude sends email, moves to Done/
10. Dashboard updated, action logged
```

---

## Next Steps After Testing

### If All Tests Pass ✅

1. Start using the system daily
2. Drop real files in Inbox/
3. Process with Claude Code
4. Consider upgrading to Silver Tier

### If Tests Fail ❌

1. Check error messages
2. Review troubleshooting section
3. Fix issues identified
4. Re-run test suite

---

## Support

- **Documentation:** See README.md
- **Skills:** See skills/SKILL.md
- **Handbook:** See Company_Handbook.md
- **Hackathon:** See main document

---

*Generated for AI Employee Bronze Tier - Personal AI Employee Hackathon 0*
