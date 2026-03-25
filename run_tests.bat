@echo off
REM Mining Bot - Test Runner for Windows
REM Este script facilita la ejecución de tests en Windows

setlocal enabledelayedexpansion

REM Color codes
set GREEN=[92m
set YELLOW=[93m
set RED=[91m
set CYAN=[96m
set WHITE=[97m
set RESET=[0m

REM Print header
cls
echo.
echo ========================================================================
echo  MINING BOT - TEST RUNNER
echo ========================================================================
echo.

REM Check Python version
python --version >nul 2>&1
if errorlevel 1 (
    echo %RED%ERROR: Python not found!%RESET%
    echo Please install Python 3.10+
    echo.
    pause
    exit /b 1
)

REM Check if virtual environment is activated
if "%VIRTUAL_ENV%"=="" (
    echo %YELLOW%WARNING: Virtual environment not activated%RESET%
    echo.
    echo Choose an option:
    echo  1. Quick validation (no venv needed)
    echo  2. Activate venv then run tests
    echo  3. Full suite
    echo.
    set /p choice="Enter option (1-3): "
) else (
    echo %GREEN%Virtual environment activated: %VIRTUAL_ENV%%RESET%
    echo.
    set choice=3
)

REM Execute based on choice
if "!choice!"=="1" (
    echo.
    echo %CYAN%Running: Quick Validation%RESET%
    echo.
    python validate.py
    goto :end
)

if "!choice!"=="2" (
    echo.
    echo %CYAN%Activating virtual environment...%RESET%
    call venv\Scripts\activate.bat
    
    echo %CYAN%Running: Unit Tests%RESET%
    echo.
    python test_mining_bot.py
    goto :end
)

if "!choice!"=="3" (
    echo.
    echo %CYAN%Running: Complete Test Suite%RESET%
    echo.
    python run_tests.py
    
    echo.
    echo %CYAN%Test Report Generated: test_report.json%RESET%
    echo.
    echo.
    echo Would you like to view the report?
    set /p view_report="(y/n): "
    
    if /i "!view_report!"=="y" (
        type test_report.json
    )
    
    goto :end
)

echo.
echo %YELLOW%Invalid choice%RESET%
echo.

:end
echo.
echo ========================================================================
echo.
pause
exit /b 0
