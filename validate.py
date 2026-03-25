"""
Mining Bot - Quick Test Validator
Script rápido para validar funcionalidad sin necesidad de setup completo
"""

import sys
import os
import subprocess
import json


def print_header(text):
    """Imprime encabezado"""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")


def print_section(text):
    """Imprime sección"""
    print(f"\n▶️  {text}")
    print(f"  {'-'*56}\n")


def check_python_version():
    """✅ Verifica versión de Python"""
    print_section("Checking Python Version")
    
    version_info = sys.version_info
    required_major = 3
    required_minor = 10
    
    current_version = f"{version_info.major}.{version_info.minor}.{version_info.micro}"
    print(f"  Current: Python {current_version}")
    print(f"  Required: Python 3.10+")
    
    if version_info.major == 3 and version_info.minor >= 10:
        print(f"  ✅ PASS\n")
        return True
    else:
        print(f"  ❌ FAIL - Please upgrade to Python 3.10+\n")
        return False


def check_imports():
    """✅ Verifica que los módulos se importan"""
    print_section("Checking Module Imports")
    
    modules = [
        ('config', 'config.py'),
        ('logger_setup', 'logger_setup.py'),
        ('modules.hardware_monitor', 'modules/hardware_monitor.py'),
        ('modules.miner_controller', 'modules/miner_controller.py'),
        ('modules.pool_manager', 'modules/pool_manager.py'),
        ('modules.watchdog', 'modules/watchdog.py'),
        ('modules.earnings_tracker', 'modules/earnings_tracker.py'),
        ('modules.withdrawal', 'modules/withdrawal.py'),
        ('modules.alerts', 'modules/alerts.py'),
    ]
    
    all_ok = True
    for module_name, file_path in modules:
        try:
            __import__(module_name)
            print(f"  ✅ {module_name:40} ({file_path})")
        except ImportError as e:
            print(f"  ❌ {module_name:40} ERROR: {str(e)[:40]}")
            all_ok = False
    
    print()
    return all_ok


def check_syntax():
    """✅ Verifica sintaxis de archivos Python"""
    print_section("Checking Python Syntax")
    
    python_files = []
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ['.git', '__pycache__', 'venv', '.venv', 'logs']]
        
        for file in files:
            if file.endswith('.py'):
                python_files.append(os.path.join(root, file))
    
    all_ok = True
    errors = []
    
    for filepath in sorted(python_files):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                code = f.read()
            compile(code, filepath, 'exec')
            status = "✅"
        except SyntaxError as e:
            status = "❌"
            errors.append(f"{filepath}: {e}")
            all_ok = False
        
        # Show only main files, not all
        if filepath.startswith('modules/') or 'test_' not in filepath:
            print(f"  {status} {filepath}")
    
    if errors:
        print("\n  Syntax Errors:")
        for error in errors:
            print(f"    - {error}")
    
    print()
    return all_ok


def check_files_exist():
    """✅ Verifica que existen archivos principales"""
    print_section("Checking Required Files")
    
    files = [
        'main.py',
        'config.py',
        'setup.py',
        'requirements.txt',
        '.env.example',
        'dashboard/app.py',
        'dashboard/templates/index.html',
        'win_service.py',
        'Dockerfile',
    ]
    
    all_ok = True
    for file in files:
        exists = os.path.exists(file)
        status = "✅" if exists else "❌"
        print(f"  {status} {file}")
        if not exists:
            all_ok = False
    
    print()
    return all_ok


def check_directories_exist():
    """✅ Verifica que existen directorios principales"""
    print_section("Checking Required Directories")
    
    dirs = [
        'modules',
        'dashboard/templates',
    ]
    
    all_ok = True
    for dir_name in dirs:
        exists = os.path.exists(dir_name)
        status = "✅" if exists else "❌"
        print(f"  {status} {dir_name}/")
        if not exists:
            all_ok = False
    
    print()
    return all_ok


def check_configuration():
    """✅ Verifica configuración"""
    print_section("Checking Configuration")
    
    all_ok = True
    
    # Check .env.example
    if os.path.exists('.env.example'):
        with open('.env.example', 'r') as f:
            content = f.read()
        
        required_keys = [
            'WALLET_ADDRESS',
            'PRIMARY_POOL',
            'CPU_THREADS',
            'FLASK_PORT',
        ]
        
        print("  .env.example keys:")
        for key in required_keys:
            if key in content:
                print(f"    ✅ {key}")
            else:
                print(f"    ❌ {key} - MISSING")
                all_ok = False
    
    print()
    return all_ok


def check_documentation():
    """✅ Verifica documentación"""
    print_section("Checking Documentation")
    
    docs = [
        'README_FINAL.md',
        'QUICK_START_SUPER.md',
        'DEPLOYMENT.md',
        'DOCKER.md',
        'DOCUMENTATION_INDEX.md',
    ]
    
    all_ok = True
    for doc in docs:
        exists = os.path.exists(doc)
        status = "✅" if exists else "❌"
        
        # Check file size
        if exists:
            size = os.path.getsize(doc)
            if size > 1000:
                print(f"  {status} {doc:30} ({size:,} bytes)")
            else:
                print(f"  ⚠️  {doc:30} ({size:,} bytes) - SMALL")
        else:
            print(f"  {status} {doc:30} - MISSING")
            all_ok = False
    
    print()
    return all_ok


def run_quick_tests():
    """✅ Ejecuta tests rápidos"""
    print_section("Running Quick Unit Tests")
    
    try:
        result = subprocess.run(
            [sys.executable, 'test_mining_bot.py', '-v'],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        # Parse output
        lines = result.stdout.split('\n')
        for line in lines[-20:]:
            if line.strip():
                print(f"  {line}")
        
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print("  ⚠️  Tests timeout (>30s)")
        return False
    except Exception as e:
        print(f"  ❌ Error running tests: {e}")
        return False


def generate_report(results):
    """Genera reporte final"""
    print_header("TEST REPORT SUMMARY")
    
    total = len(results)
    passed = sum(1 for r in results.values() if r)
    failed = total - passed
    
    print(f"Total Checks: {total}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    
    if failed == 0:
        success_rate = 100.0
        status = "✅ EXCELLENT"
    else:
        success_rate = (passed / total) * 100
        status = "⚠️  NEEDS ATTENTION" if failed <= 2 else "❌ CRITICAL"
    
    print(f"\nSuccess Rate: {success_rate:.1f}%")
    print(f"Status: {status}\n")
    
    if failed > 0:
        print("Failed checks:")
        for name, result in results.items():
            if not result:
                print(f"  - {name}")
    
    return failed == 0


def main():
    """Función principal"""
    print_header("🔍 MINING BOT - QUICK VALIDATOR")
    
    results = {}
    
    # Run checks
    checks = [
        ("Python Version", check_python_version),
        ("File Existence", check_files_exist),
        ("Directory Existence", check_directories_exist),
        ("Python Syntax", check_syntax),
        ("Module Imports", check_imports),
        ("Configuration", check_configuration),
        ("Documentation", check_documentation),
    ]
    
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print(f"  ❌ Error in {name}: {e}\n")
            results[name] = False
    
    # Generate report
    success = generate_report(results)
    
    print("\nNext Steps:")
    if success:
        print("  1. ✅ All checks passed!")
        print("  2. Run: python setup.py")
        print("  3. Run: python main.py")
        print("  4. Open: http://localhost:5000")
    else:
        print("  1. ⚠️  Fix failed checks above")
        print("  2. Check Python version is 3.10+")
        print("  3. Check all files exist")
        print("  4. Run: pip install -r requirements.txt")
    
    print("\nFor full test suite:")
    print("  python run_tests.py\n")
    
    return 0 if success else 1


if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)
