@echo off
setlocal enableextensions disabledelayedexpansion
cd /d "%~dp0" || (
    pause
    exit /b 1
)
set "ERRORLEVEL="
"runtime\python.exe" -u -E -s -B -m application <nul
set "app_exit=%errorlevel%"
pause
exit /b %app_exit%
