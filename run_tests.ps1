# Mining Bot - Test Runner for PowerShell
# Ejecuta los tests del Mining Bot en PowerShell

# Colors
$Green = 'Green'
$Yellow = 'Yellow'
$Red = 'Red'
$Cyan = 'Cyan'
$White = 'White'

# Print header
Clear-Host
Write-Host ""
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host "  MINING BOT - TEST RUNNER (PowerShell)" -ForegroundColor Cyan
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found!" -ForegroundColor Red
    Write-Host "Please install Python 3.10+" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Menu
Write-Host ""
Write-Host "Choose a test option:" -ForegroundColor Cyan
Write-Host ""
Write-Host "  1. Quick Validation (2 minutes)" -ForegroundColor White
Write-Host "     - Python version, files, directories, syntax, imports" -ForegroundColor Gray
Write-Host ""
Write-Host "  2. Unit Tests (5 minutes)" -ForegroundColor White
Write-Host "     - 45+ tests for all modules" -ForegroundColor Gray
Write-Host ""
Write-Host "  3. Integration Tests (5 minutes)" -ForegroundColor White
Write-Host "     - 30+ tests for system integration" -ForegroundColor Gray
Write-Host ""
Write-Host "  4. Full Test Suite (10-15 minutes)" -ForegroundColor White
Write-Host "     - All tests + detailed report" -ForegroundColor Gray
Write-Host ""
Write-Host "  5. Custom Test" -ForegroundColor White
Write-Host "     - Run specific test or module" -ForegroundColor Gray
Write-Host ""
Write-Host "  6. Exit" -ForegroundColor White
Write-Host ""

$choice = Read-Host "Enter option (1-6)"

switch ($choice) {
    "1" {
        Write-Host ""
        Write-Host "Running: Quick Validation" -ForegroundColor Cyan
        Write-Host "==========================================" -ForegroundColor Cyan
        Write-Host ""
        
        python validate.py
        
        Write-Host ""
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ Validation PASSED" -ForegroundColor Green
        } else {
            Write-Host "✗ Validation FAILED" -ForegroundColor Red
        }
    }
    
    "2" {
        Write-Host ""
        Write-Host "Running: Unit Tests" -ForegroundColor Cyan
        Write-Host "==========================================" -ForegroundColor Cyan
        Write-Host ""
        
        python test_mining_bot.py -v
        
        Write-Host ""
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ Unit Tests PASSED" -ForegroundColor Green
        } else {
            Write-Host "✗ Unit Tests FAILED" -ForegroundColor Yellow
        }
    }
    
    "3" {
        Write-Host ""
        Write-Host "Running: Integration Tests" -ForegroundColor Cyan
        Write-Host "==========================================" -ForegroundColor Cyan
        Write-Host ""
        
        python test_integration.py -v
        
        Write-Host ""
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ Integration Tests PASSED" -ForegroundColor Green
        } else {
            Write-Host "✗ Integration Tests FAILED" -ForegroundColor Yellow
        }
    }
    
    "4" {
        Write-Host ""
        Write-Host "Running: Complete Test Suite" -ForegroundColor Cyan
        Write-Host "==========================================" -ForegroundColor Cyan
        Write-Host ""
        
        python run_tests.py
        
        Write-Host ""
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✓ Full Suite PASSED" -ForegroundColor Green
            
            # Ask if view report
            Write-Host ""
            Write-Host "Test report saved: test_report.json" -ForegroundColor Cyan
            $viewReport = Read-Host "View report? (y/n)"
            
            if ($viewReport.ToLower() -eq "y") {
                Get-Content test_report.json | python -m json.tool
            }
        } else {
            Write-Host "✗ Full Suite FAILED" -ForegroundColor Red
        }
    }
    
    "5" {
        Write-Host ""
        Write-Host "Custom Test Runner" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "Examples:" -ForegroundColor Yellow
        Write-Host "  python -m unittest test_mining_bot.TestConfig" -ForegroundColor Gray
        Write-Host "  python -m unittest test_mining_bot.TestConfig.test_config_loading" -ForegroundColor Gray
        Write-Host "  python test_mining_bot.py -v" -ForegroundColor Gray
        Write-Host ""
        
        $customTest = Read-Host "Enter test command"
        
        if ($customTest) {
            Write-Host ""
            Write-Host "Running: $customTest" -ForegroundColor Cyan
            Write-Host ""
            
            Invoke-Expression $customTest
        }
    }
    
    "6" {
        Write-Host "Goodbye!" -ForegroundColor Cyan
        exit 0
    }
    
    default {
        Write-Host "Invalid option" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host ""

# Ask if continue
$continue = Read-Host "Run another test? (y/n)"
if ($continue.ToLower() -eq "y") {
    & $MyInvocation.MyCommand.Path
}

Write-Host "Thank you for testing Mining Bot!" -ForegroundColor Green
Write-Host ""
