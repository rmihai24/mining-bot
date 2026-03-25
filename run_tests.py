"""
Mining Bot - Test Suite Runner
Ejecuta todos los tests y genera un reporte completo
"""

import subprocess
import sys
import os
import json
from datetime import datetime


class TestSuiteRunner:
    """Ejecutor principal de tests con reporte"""
    
    def __init__(self):
        self.results = {}
        self.start_time = None
        self.end_time = None
    
    def print_header(self, title):
        """Imprime un encabezado"""
        print("\n" + "="*70)
        print(f"  {title}")
        print("="*70 + "\n")
    
    def print_section(self, title):
        """Imprime un título de sección"""
        print(f"\n📋 {title}")
        print("-" * 70)
    
    def run_command(self, command, description):
        """Ejecuta un comando y retorna el resultado"""
        print(f"\n▶️  {description}")
        try:
            # Set UTF-8 encoding for subprocess
            env = os.environ.copy()
            env['PYTHONIOENCODING'] = 'utf-8'
            
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                encoding='utf-8',
                errors='replace',
                shell=True,
                env=env
            )
            
            success = result.returncode == 0
            self.results[description] = {
                'success': success,
                'return_code': result.returncode,
                'output': result.stdout,
                'error': result.stderr,
            }
            
            # Mostrar estado
            status = "✅ PASS" if success else "❌ FAIL"
            print(f"   Status: {status}")
            
            return success
        except Exception as e:
            print(f"   ❌ ERROR: {e}")
            self.results[description] = {
                'success': False,
                'error': str(e),
            }
            return False
    
    def run_all_tests(self):
        """Ejecuta toda la suite de tests"""
        self.print_header("🧪 MINING BOT - COMPLETE TEST SUITE")
        
        self.start_time = datetime.now()
        print(f"Started: {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # 1. Unit Tests
        self.print_section("UNIT TESTS")
        unit_success = self.run_command(
            f"{sys.executable} test_mining_bot.py",
            "Running unit tests (test_mining_bot.py)"
        )
        
        # 2. Integration Tests
        self.print_section("INTEGRATION TESTS")
        integration_success = self.run_command(
            f"{sys.executable} test_integration.py",
            "Running integration tests (test_integration.py)"
        )
        
        # 3. Code Quality Checks
        self.print_section("CODE QUALITY CHECKS")
        self.check_python_syntax()
        
        # 4. Structure Verification
        self.print_section("STRUCTURE VERIFICATION")
        self.verify_project_structure()
        
        # 5. Dependencies Check
        self.print_section("DEPENDENCIES CHECK")
        self.check_dependencies()
        
        # 6. Configuration Validation
        self.print_section("CONFIGURATION VALIDATION")
        self.validate_configuration()
        
        self.end_time = datetime.now()
        
        return unit_success and integration_success
    
    def check_python_syntax(self):
        """Verifica la sintaxis de todos los archivos Python"""
        print("\nChecking Python syntax...")
        
        python_files = []
        for root, dirs, files in os.walk('.'):
            dirs[:] = [d for d in dirs if d not in ['.git', '__pycache__', 'venv', '.venv', 'logs']]
            
            for file in files:
                if file.endswith('.py') and not file.startswith('test_'):
                    python_files.append(os.path.join(root, file))
        
        all_valid = True
        for filepath in python_files:
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    code = f.read()
                compile(code, filepath, 'exec')
                print(f"   ✅ {filepath}")
            except SyntaxError as e:
                print(f"   ❌ {filepath}: {e}")
                all_valid = False
        
        self.results['Python Syntax Check'] = {'success': all_valid}
    
    def verify_project_structure(self):
        """Verifica la estructura del proyecto"""
        print("\nVerifying project structure...")
        
        required_files = [
            'main.py',
            'config.py',
            'logger_setup.py',
            'setup.py',
            'requirements.txt',
            '.env.example',
            'dashboard/app.py',
            'dashboard/templates/index.html',
            'win_service.py',
            'Dockerfile',
            'docker-compose.yml',
        ]
        
        required_dirs = [
            'modules',
            'dashboard/templates',
        ]
        
        all_present = True
        
        # Check files
        for file in required_files:
            if os.path.exists(file):
                print(f"   ✅ {file}")
            else:
                print(f"   ❌ {file} - MISSING")
                all_present = False
        
        # Check directories
        for directory in required_dirs:
            if os.path.exists(directory):
                print(f"   ✅ {directory}/")
            else:
                print(f"   ❌ {directory}/ - MISSING")
                all_present = False
        
        self.results['Project Structure'] = {'success': all_present}
    
    def check_dependencies(self):
        """Verifica las dependencias instaladas"""
        print("\nChecking dependencies...")
        
        required_packages = [
            ('flask', 'Flask'),
            ('psutil', 'psutil'),
            ('requests', 'requests'),
        ]
        
        all_installed = True
        
        for package_name, import_name in required_packages:
            try:
                __import__(import_name)
                print(f"   ✅ {package_name}")
            except ImportError:
                print(f"   ⚠️  {package_name} - NOT INSTALLED")
                all_installed = False
        
        self.results['Dependencies'] = {'success': all_installed}
    
    def validate_configuration(self):
        """Valida la configuración"""
        print("\nValidating configuration...")
        
        validation_ok = True
        
        # Check .env.example
        if os.path.exists('.env.example'):
            with open('.env.example', 'r') as f:
                content = f.read()
            
            required_keys = [
                'WALLET_ADDRESS',
                'PRIMARY_POOL',
                'CPU_THREADS',
            ]
            
            for key in required_keys:
                if key in content:
                    print(f"   ✅ {key} in .env.example")
                else:
                    print(f"   ❌ {key} MISSING in .env.example")
                    validation_ok = False
        
        # Check requirements.txt
        if os.path.exists('requirements.txt'):
            with open('requirements.txt', 'r') as f:
                content = f.read()
            
            required_packages = ['flask', 'psutil', 'requests']
            
            for package in required_packages:
                if package.lower() in content.lower():
                    print(f"   ✅ {package} in requirements.txt")
                else:
                    print(f"   ❌ {package} MISSING in requirements.txt")
                    validation_ok = False
        
        self.results['Configuration Validation'] = {'success': validation_ok}
    
    def generate_report(self):
        """Genera un reporte completo"""
        self.print_header("📊 TEST REPORT")
        
        print(f"Start Time: {self.start_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"End Time:   {self.end_time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        duration = self.end_time - self.start_time
        print(f"Duration:   {duration}\n")
        
        # Summary
        total_checks = len(self.results)
        passed = sum(1 for r in self.results.values() if r.get('success', False))
        failed = total_checks - passed
        
        print("SUMMARY")
        print("-" * 70)
        print(f"Total Checks:  {total_checks}")
        print(f"✅ Passed:      {passed}")
        print(f"❌ Failed:      {failed}")
        
        if failed == 0:
            print(f"\n🎉 SUCCESS RATE: 100%")
        else:
            percentage = (passed / total_checks) * 100
            print(f"\n⚠️  SUCCESS RATE: {percentage:.1f}%")
        
        # Details
        print("\n" + "="*70)
        print("DETAILED RESULTS")
        print("="*70 + "\n")
        
        for test_name, result in self.results.items():
            status = "✅ PASS" if result.get('success', False) else "❌ FAIL"
            print(f"{status} - {test_name}")
            
            if 'return_code' in result and result['return_code'] != 0:
                if result.get('error'):
                    print(f"    Error: {result['error'][:100]}")
    
    def save_report(self, filename='test_report.json'):
        """Guarda un reporte en JSON"""
        report = {
            'timestamp': self.start_time.isoformat(),
            'duration': str(self.end_time - self.start_time),
            'results': {}
        }
        
        for test_name, result in self.results.items():
            report['results'][test_name] = {
                'success': result.get('success', False),
                'return_code': result.get('return_code'),
            }
        
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"\n📁 Report saved to: {filename}")


def main():
    """Función principal"""
    runner = TestSuiteRunner()
    
    try:
        # Run all tests
        success = runner.run_all_tests()
        
        # Generate report
        runner.generate_report()
        
        # Save report
        runner.save_report()
        
        # Final status
        print("\n" + "="*70)
        if success:
            print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
        else:
            print("⚠️  SOME TESTS HAD ISSUES - SEE ABOVE")
        print("="*70 + "\n")
        
        return 0 if success else 1
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Tests interrupted by user")
        return 1
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        return 1


if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)
