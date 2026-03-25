@echo off
REM Install Mining Bot as Windows Service
REM Run this with Administrator privileges

echo ===================================================
echo Mining Bot - Windows Service Installer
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

echo [1] Activating virtual environment...
if not exist venv (
    echo ERROR: Virtual environment not found!
    echo Run setup.py first
    pause
    exit /b 1
)

call venv\Scripts\activate.bat

echo [2] Installing pywin32...
pip install pywin32 --quiet

echo [3] Installing service...
python win_service.py install

echo [4] Starting service...
python win_service.py start

echo.
echo ===================================================
echo ✅ Mining Bot installed as Windows Service!
echo ===================================================
echo.
echo Service Name: MiningBot
echo Display Name: Mining Bot - Monero Miner
echo.
echo To manage the service:
echo   - View status: python win_service.py status
echo   - Stop: python win_service.py stop
echo   - Restart: python win_service.py restart
echo   - Remove: run uninstall_service.bat
echo.
echo Dashboard: http://localhost:5000
echo Logs: logs/miningbot.log
echo.
pause
