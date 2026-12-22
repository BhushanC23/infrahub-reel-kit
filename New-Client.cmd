@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
 echo Run Setup.cmd first.
 pause
 exit /b 1
)
".venv\Scripts\python.exe" engine\projects.py client-wizard
if errorlevel 1 goto failed

exit /b 0
:failed
echo Check the message above. Your existing work has been preserved.
pause
exit /b 1
