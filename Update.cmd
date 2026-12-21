@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File "%~dp0update.ps1"
if errorlevel 1 (
 echo Update stopped. Read the message above. Your existing projects stay local.
 pause
 exit /b 1
)
echo Update complete. Reopen the project in Codex.
pause
