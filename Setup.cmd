@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File "%~dp0setup.ps1"
if errorlevel 1 (
 echo Setup incomplete. Read the message above. Fix it and rerun Setup.
 pause
 exit /b 1
)
echo Setup verified. Open this folder in Codex.
pause
