@echo off
title install requirements
echo Installing necessary libraries...
echo.

if not exist requirements.txt (
    echo Error: requirements.txt file not found!
    pause
    exit /b
)

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo Python is not installed.
    echo Downloading Python 3.12 installer...
    curl -L -o python_installer.exe https://www.python.org/ftp/python/3.12.1/python-3.12.1-amd64.exe
    
    echo.
    echo Installing Python 3.12...
    echo Please wait, this may take a few minutes...
    start /wait python_installer.exe /quiet PrependPath=1 Include_test=0
    
    echo.
    echo Python installation complete.
    echo Cleaning up installer...
    del python_installer.exe
    
    echo.
    echo ==========================================
    echo IMPORTANT: Python has been installed.
    echo Please CLOSE this window and RUN this file again
    echo to continue installing requirements.
    echo ==========================================
    pause
    exit /b
)

REM Check existing venv validity
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -c "exit(0)" >nul 2>&1
    if errorlevel 1 (
        echo Found broken virtual environment ^(likely copied^). Recreating...
        rmdir /s /q .venv
    ) else (
        echo Found valid virtual environment.
    )
)

REM Create venv if missing
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    if %errorlevel% neq 0 (
        echo Failed to create virtual environment.
        pause
        exit /b
    )
)

REM Install requirements
echo Installing requirements...
".venv\Scripts\pip.exe" install -r requirements.txt

if %errorlevel% equ 0 (
    echo.
    echo ==========================================
    echo Installation completed successfully!
    echo You can now run the program.
    echo ==========================================
) else (
    echo.
    echo ==========================================
    echo An error occurred during installation.
    echo ==========================================
)

pause
