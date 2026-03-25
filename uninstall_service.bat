@echo off
REM Uninstall Mining Bot from Windows Service
REM Run this with Administrator privileges

echo ===================================================
echo Mining Bot - Windows Service Uninstaller
echo ===================================================
echo.

REM Check for admin privileges
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script requires Administrator privileges!
    echo Please right-click and select "Run as administrator"
    pause
    exit /b 1
)

echo [1] Stopping service...
python win_service.py stop

echo [2] Removing service...
python win_service.py remove

echo.
echo ===================================================
echo ✅ Mining Bot service removed!
echo ===================================================
echo.
echo Note: To run manually, use: python main.py
echo.
pause
