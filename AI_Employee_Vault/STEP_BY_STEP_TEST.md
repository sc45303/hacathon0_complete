# Complete Testing Guide - Step by Step

## Overview

This guide shows you exactly how to test each component of the AI Employee Bronze Tier.

---

## System Flow

```
1. Drop file in Inbox/
   ↓
2. File System Watcher detects it (within 10 seconds)
   - Moves file to Needs_Action/
   - Creates FILE_<name>.md metadata
   ↓
3. Run Orchestrator
   - Scans Needs_Action/
   - Creates current_task.md
   ↓
4. Trigger Claude Code
   - Processes files
   - Moves to Done/
   - Updates Dashboard.md
   ↓
5. Check Results
   - Dashboard updated
   - Logs created
   - Files in Done/
```

---

## Step-by-Step Testing

### STEP 1: Start File System Watcher

**Terminal 1 (Keep this running):**

```powershell
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python filesystem_watcher.py
```

**Expected Output:**
```
[INFO] No vault path specified, using parent directory: ..
[INFO] To use a different path, run: python filesystem_watcher.py <path>
2026-03-01 01:32:27,556 - FileSystemWatcher - INFO - FileSystemWatcher initialized
2026-03-01 01:32:27,557 - FileSystemWatcher - INFO - Watching: ..\Inbox
2026-03-01 01:32:27,557 - FileSystemWatcher - INFO - Output: ..\Needs_Action
2026-03-01 01:32:27,557 - FileSystemWatcher - INFO - Starting FileSystemWatcher (interval: 10s)
```

**✅ Verify:** Watcher is running and watching `..\Inbox`

**⚠️ Keep Terminal 1 open - don't close it!**

---

### STEP 2: Create Test File in Inbox

**Terminal 2:**

```powershell
echo "This is a test. Please process this file and tell me what it contains." > "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\Inbox\my_test.txt"
```

**Alternative (Manual):**
1. Open Notepad
2. Type: "This is a test file"
3. Save as: `C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\Inbox\my_test.txt`

---

### STEP 3: Watch It Get Processed

**Watch Terminal 1** (within 10 seconds):

**Expected Output:**
```
2026-03-01 01:35:00,000 - FileSystemWatcher - INFO - Created action file: FILE_my_test.md
```

**✅ Verify:** You see "Created action file: FILE_my_test.md"

---

### STEP 4: Verify Files Moved

**Check folders:**

```powershell
# Check Inbox (should be empty)
dir "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\Inbox"

# Check Needs_Action (should have files)
dir "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\Needs_Action"
```

**Expected Result:**
```
Inbox/:
(empty)

Needs_Action/:
FILE_my_test.md
my_test.txt
```

**✅ Verify:** Files moved from Inbox to Needs_Action

---

### STEP 5: Run Orchestrator

**Terminal 2:**

```powershell
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python orchestrator.py
```

**Expected Output:**
```
[INFO] No vault path specified, using parent directory: ..
[INFO] To use a different path, run: python orchestrator.py <path>
2026-03-01 01:40:00,000 - Orchestrator - INFO - Orchestrator initialized
2026-03-01 01:40:00,000 - Orchestrator - INFO - Vault: ..
2026-03-01 01:40:00,000 - Orchestrator - INFO - Running orchestration cycle
2026-03-01 01:40:00,000 - Orchestrator - INFO - Dashboard updated: Pending tasks: 2
2026-03-01 01:40:00,000 - Orchestrator - INFO - Found 1 pending item(s)
2026-03-01 01:40:00,000 - Orchestrator - INFO - Triggering Claude Code for task: Process 1 pending item(s)...
2026-03-01 01:40:00,000 - Orchestrator - INFO - Task file created: current_task.md
```

**✅ Verify:** You see "Task file created: current_task.md"

---

### STEP 6: Verify Task File Created

```powershell
dir "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\current_task.md"
```

**Expected:** File exists

**View content:**
```powershell
type "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\current_task.md"
```

---

### STEP 7: Trigger Claude Code

**Terminal 2:**

```powershell
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault
claude "Read current_task.md and process all files in Needs_Action folder according to the Company Handbook. Create a plan if needed, and move completed items to Done folder."
```

**⚠️ If you don't have Claude Code installed:**

```powershell
# Install Claude Code
npm install -g @anthropic/claude-code

# Login
claude login

# Check version
claude --version
```

---

### STEP 8: Check Results

**After Claude finishes:**

**1. Check Dashboard.md:**
```powershell
type "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\Dashboard.md"
```

Look for new entries under "## Recent Activity"

**2. Check Done folder:**
```powershell
dir "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\Done"
```

Should have processed files

**3. Check Logs:**
```powershell
dir "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\Logs"
type "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\Logs\2026-03-01.json"
```

---

## Quick Test Commands

### Test Everything at Once

```powershell
# Run automated test suite
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault
python scripts\test_bronze_tier.py .
```

**Expected:** 7/7 tests passed

---

## Common Issues & Solutions

### Issue 1: Watcher doesn't detect files

**Problem:** Files stay in Inbox

**Solution:**
1. Check watcher is running (Terminal 1 should show logs)
2. Wait up to 10 seconds (check interval)
3. Check logs: `type scripts\logs\filesystem_watcher.log`
4. Restart watcher if needed

---

### Issue 2: Orchestrator says "Dashboard.md not found"

**Problem:** 
```
WARNING - Dashboard.md not found
```

**Solution:**
Run orchestrator from scripts folder with `..` path:
```powershell
cd scripts
python orchestrator.py ..
```

Or just:
```powershell
cd scripts
python orchestrator.py
```
(Now defaults to parent directory)

---

### Issue 3: Claude Code not found

**Problem:**
```
'claude' is not recognized as a command
```

**Solution:**
```powershell
# Install Claude Code
npm install -g @anthropic/claude-code

# Verify installation
claude --version
```

---

### Issue 4: No files in Needs_Action

**Problem:** Orchestrator says "No work to do"

**Solution:**
1. Drop a file in Inbox first
2. Wait for watcher to process it
3. Check Needs_Action has .md files
4. Run orchestrator again

---

## Verification Checklist

Use this to verify everything is working:

### File System Watcher
- [ ] Watcher starts without errors
- [ ] Shows "Watching: ..\Inbox"
- [ ] Shows "Starting FileSystemWatcher"
- [ ] Detects new file within 10 seconds
- [ ] Creates FILE_<name>.md metadata file
- [ ] Moves original file to Needs_Action

### Orchestrator
- [ ] Runs without errors
- [ ] Shows "Vault: .."
- [ ] Finds pending items in Needs_Action
- [ ] Creates current_task.md
- [ ] Updates Dashboard.md
- [ ] Logs actions

### Claude Code Integration
- [ ] Claude reads current_task.md
- [ ] Claude processes Needs_Action files
- [ ] Files moved to Done/
- [ ] Dashboard.md updated
- [ ] Logs created in Logs/

### Overall System
- [ ] All 7 automated tests pass
- [ ] Can process a file end-to-end
- [ ] Dashboard shows activity
- [ ] Logs contain entries

---

## Expected Behavior Summary

| Component | Input | Output |
|-----------|-------|--------|
| **Watcher** | File in Inbox/ | File + metadata in Needs_Action/ |
| **Orchestrator** | Files in Needs_Action/ | current_task.md |
| **Claude Code** | current_task.md | Processed files in Done/, Dashboard updated, Logs created |

---

## Test Script Results

When you run `python scripts\test_bronze_tier.py .`:

**Expected Output:**
```
============================================================
            AI EMPLOYEE BRONZE TIER - TEST SUITE            
============================================================

[PASS] Folder exists: Inbox/
[PASS] Folder exists: Needs_Action/
...
[PASS] All read/write operations working

============================================================
                        TEST SUMMARY                        
============================================================
Overall: 7/7 tests passed

[SUCCESS] ALL TESTS PASSED! Bronze Tier is ready!
```

---

## Next Steps After Testing

1. ✅ All tests pass → System is ready!
2. Open vault in Obsidian
3. Start using for real tasks
4. Consider upgrading to Silver Tier

---

## Support Files

- `README.md` - Full documentation
- `TESTING_GUIDE.md` - Detailed testing guide
- `QUICK_TEST.md` - Quick reference
- `skills/SKILL.md` - Agent Skills documentation
- `Company_Handbook.md` - Rules and guidelines

---

*Generated: 2026-03-01*  
*AI Employee Bronze Tier v0.1*
