@echo off
title خادم إبرة وخيط
color 0f
echo ======================================================================
echo    Starting Ebra Wa Khait Server...
echo ======================================================================
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" serve.py
) else (
    python serve.py
)
pause
