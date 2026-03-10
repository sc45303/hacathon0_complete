# Quick Test Commands

## Automated Test (Run First)

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault
python scripts\test_bronze_tier.py .
```

✅ **Result:** 7/7 tests passed

---

## Manual Test - Step by Step

### Step 1: Start File System Watcher

Open Terminal 1:
```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python filesystem_watcher.py ..
```

Keep this terminal open - the watcher will run continuously.

### Step 2: Drop a Test File

Open Terminal 2:
```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault
echo "Please process this test file and summarize its content." > Inbox\test_demo.txt
```

### Step 3: Watch It Process

In Terminal 1, you should see within 10 seconds:
```
[PASS] Created action file: FILE_test_demo.md
```

### Step 4: Verify Files Moved

Check these folders:
- `Inbox/` - Should be empty
- `Needs_Action/` - Should have `test_demo.txt` and `FILE_test_demo.md`

### Step 5: Run Orchestrator

In Terminal 2:
```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts
python orchestrator.py ..
```

You should see:
```
[PASS] Task file created: current_task.md
```

### Step 6: Trigger Claude Code

```bash
cd C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault
claude "Read current_task.md and process all files in Needs_Action folder according to Company Handbook"
```

### Step 7: Verify Results

Open Obsidian and check:
1. **Dashboard.md** - Should have new activity
2. **Done/** folder - Should have processed files
3. **Logs/** folder - Should have audit log

---

## Quick Commands Reference

| Task | Command |
|------|---------|
| Run tests | `python scripts\test_bronze_tier.py .` |
| Start watcher | `python filesystem_watcher.py ..` |
| Run orchestrator | `python orchestrator.py ..` |
| Continuous orchestrator | `python orchestrator.py .. --continuous --interval 60` |
| Check Python version | `python --version` |
| Open Obsidian | `obsidian .` (or manually open) |

---

## Expected Test Output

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

## Troubleshooting

### If Watcher Doesn't Work

1. Check Python version: `python --version` (need 3.13+)
2. Check logs: `type scripts\logs\filesystem_watcher.log`
3. Restart watcher
4. Verify Inbox folder exists

### If Orchestrator Doesn't Work

1. Check Needs_Action has files
2. Run: `python orchestrator.py .. --verbose`
3. Check logs: `type scripts\logs\orchestrator.log`

### If Claude Code Not Available

1. Install: `npm install -g @anthropic/claude-code`
2. Login: `claude login`
3. Check: `claude --version`

---

## Test Files Created

These files are created during testing (safe to delete):
- `Inbox/test_demo.txt` - Test file
- `current_task.md` - Orchestrator task file
- `Logs/YYYY-MM-DD.json` - Daily audit log

---

*Generated: 2026-02-28*  
*AI Employee Bronze Tier v0.1*
