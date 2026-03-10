# Testing AI Employee Task Automation
Write-Host "=== Testing AI Employee Task ===" -ForegroundColor Cyan

# Check if task exists
$task = Get-ScheduledTask -TaskName "AI_Employee_Auto_Executor" -ErrorAction SilentlyContinue
if ($task) {
    Write-Host "✅ Task found" -ForegroundColor Green
    Write-Host "State: $($task.State)"
} else {
    Write-Host "❌ Task not found" -ForegroundColor Red
    exit
}

# Run the task
Write-Host "`n🚀 Running task..." -ForegroundColor Yellow
Start-ScheduledTask -TaskName "AI_Employee_Auto_Executor"

# Wait
Write-Host "⏳ Waiting 20 seconds..." -ForegroundColor Yellow
Start-Sleep -Seconds 20

# Check result
Write-Host "`n📊 Checking result..." -ForegroundColor Yellow
$taskInfo = Get-ScheduledTaskInfo -TaskName "AI_Employee_Auto_Executor"
Write-Host "Last Run Time: $($taskInfo.LastRunTime)"
Write-Host "Last Task Result: $($taskInfo.LastTaskResult)"

if ($taskInfo.LastTaskResult -eq 0) {
    Write-Host "`n✅ SUCCESS! Task ran correctly" -ForegroundColor Green
} else {
    Write-Host "`n❌ ERROR! Task failed with code: $($taskInfo.LastTaskResult)" -ForegroundColor Red
    Write-Host "Common error codes:"
    Write-Host "  0 = Success"
    Write-Host "  2147942402 = File not found (check Python path)"
    Write-Host "  2147942403 = Path not found (check working directory)"
}

# Check logs
Write-Host "`n📁 Checking logs..." -ForegroundColor Yellow
$logFile = "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\Logs\auto_executor.log"
if (Test-Path $logFile) {
    Write-Host "✅ Log file exists" -ForegroundColor Green
    Write-Host "Last 10 lines:"
    Get-Content $logFile -Tail 10
} else {
    Write-Host "❌ Log file not found" -ForegroundColor Red
    Write-Host "Task may not have executed"
}
