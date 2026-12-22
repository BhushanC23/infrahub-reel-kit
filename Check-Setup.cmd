@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
 echo Run Setup.cmd first.
 pause
 exit /b 1
)
".venv\Scripts\python.exe" -m pip check
if errorlevel 1 goto failed
".venv\Scripts\python.exe" engine\ready.py
if errorlevel 1 goto failed
pause
exit /b 0
:failed
echo Check the message above. Your existing work has been preserved.
pause
exit /b 1
