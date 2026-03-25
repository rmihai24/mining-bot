@echo off
REM Quick start script for Mining Bot
REM Double-click to run the mining bot

echo ===================================================
echo Mining Bot - Monero Miner
echo ===================================================
echo.

REM Check if virtual environment exists
if not exist venv (
    echo [!] Virtual environment not found!
    echo.
    echo Initializing setup...
    python setup.py
    if errorlevel 1 (
        echo Setup failed!
        pause
        exit /b 1
    )
)

echo [1] Activating virtual environment...
call venv\Scripts\activate.bat

echo [2] Starting Mining Bot...
echo.
python main.py

REM If we reach here, bot has stopped
echo.
echo Mining bot stopped.
pause
