@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "ERRORLEVEL="
"runtime\python.exe" -E -s -B -m application %*
set "app_exit=%errorlevel%"
pause
exit /b %app_exit%
