
# AI Employee Task Scheduler Setup Script (USER VERSION)
  Write-Host "Creating AI Employee Auto Executor Task..." -ForegroundColor Cyan
  $taskName = "AI_Employee_Auto_Executor"
  $taskPath = "C:\Users\Pcw\OneDrive\Desktop\hacatoon-0\Personal_AI_Employee_FTEs\AI_Employee_Vault\scripts"
  # REPLACE WITH YOUR ACTUAL PYTHON PATH
   $pythonExe = "C:\Users\Pcw\AppData\Local\Programs\Python\Python313\python.exe"
   $scriptArgs = "auto_executor.py --once"
   $action = New-ScheduledTaskAction -Execute "$pythonExe" -Argument "$scriptArgs" -WorkingDirectory "$taskPath"
   $trigger = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5) -RepetitionDuration (New-TimeSpan -Days 365)
    $settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
    # Run as current user instead of SYSTEM
    $principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Highest
    Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Description "AI Employee Auto Executor - Runs every 5 minutes" -Force
    Write-Host "Task '$taskName' created successfully!" -ForegroundColor Green
    Write-Host "Task Name: $taskName"
    Write-Host "Running as user: $env:USERNAME"





