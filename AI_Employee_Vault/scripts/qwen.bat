@echo off
REM QWEN AI EMPLOYEE - Quick Command
REM Usage: qwen "your command here"

cd /d "%~dp0"
python qwen_employee.py %*
