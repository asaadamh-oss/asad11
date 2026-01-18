@echo off
set "SCRIPT_DIR=%~dp0"
set "SHORTCUT_PATH=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\StartSewingSystem.lnk"
set "TARGET_PATH=%SCRIPT_DIR%run_background.vbs"
set "WORKING_DIR=%SCRIPT_DIR%"
set "ICON_PATH=%SCRIPT_DIR%app\static\img\scissors_logo.png"

echo Creating startup shortcut...
echo Target: %TARGET_PATH%
echo Startup Folder: %SHORTCUT_PATH%

powershell "$s=(New-Object -COM WScript.Shell).CreateShortcut('%SHORTCUT_PATH%');$s.TargetPath='%TARGET_PATH%';$s.WorkingDirectory='%WORKING_DIR%';$s.IconLocation='%ICON_PATH%';$s.Save()"

echo.
echo Done! The system will now start automatically when you turn on your computer.
echo You can also double-click 'run_background.vbs' to start it manually without a window.
pause
