@echo off
cd /d "%~dp0"
echo [1/3] Checking tools and installing locked packages. Keep internet connected.
powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File "%~dp0setup.ps1"
if errorlevel 1 (
 echo Setup incomplete. Read the message above. Fix it and rerun Setup.
 pause
 exit /b 1
)
echo [3/3] READY - Open this folder as a project in Codex.
echo Open START-HERE.html for a walkthrough. Run New-Project.cmd for each new video.
pause
