@echo off
setlocal
cd /d "%~dp0" || exit /b 1
"runtime\python.exe" -E -s -B -m application %*
