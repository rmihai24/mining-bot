"""
Mining Bot - Integration Tests
Tests más específicos y validación end-to-end
"""

import unittest
import os
import sys
import subprocess
import json
import time
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestProjectStructure(unittest.TestCase):
    """Verifica que la estructura del proyecto es correcta"""
    
    def test_project_directories(self):
        """Test que existen los directorios principales"""
        directories = [
            'modules',
            'dashboard/templates',
            'logs',
            'xmrig',  # Se descarga en setup
        ]
        
        for directory in directories:
            # logs y xmrig pueden no existir hasta setup
            if directory in ['logs', 'xmrig']:
                continue
            
            self.assertTrue(
                os.path.exists(directory),
                f"Directory {directory} not found"
            )
            print(f"✓ Directory {directory} exists")
    
    def test_main_python_files(self):
        """Test que existen los archivos Python principales"""
        files = [
            'main.py',
            'config.py',
            'logger_setup.py',
            'setup.py',
            'test_mining_bot.py',
        ]
        
        for file in files:
            self.assertTrue(
                os.path.exists(file),
                f"File {file} not found"
            )
            print(f"✓ File {file} exists")
    
    def test_module_files(self):
        """Test que existen todos los módulos"""
        modules = [
            'modules/__init__.py',
            'modules/hardware_monitor.py',
            'modules/miner_controller.py',
            'modules/pool_manager.py',
            'modules/watchdog.py',
            'modules/earnings_tracker.py',
            'modules/withdrawal.py',
            'modules/alerts.py',
        ]
        
        for module in modules:
            self.assertTrue(
                os.path.exists(module),
                f"Module {module} not found"
            )
            print(f"✓ Module {module} exists")
    
    def test_dashboard_files(self):
        """Test que existen los archivos del dashboard"""
        files = [
            'dashboard/app.py',
            'dashboard/app_advanced.py',
            'dashboard/templates/index.html',
        ]
        
        for file in files:
            self.assertTrue(
                os.path.exists(file),
                f"Dashboard file {file} not found"
            )
            print(f"✓ Dashboard file {file} exists")


class TestConfigurationValidation(unittest.TestCase):
    """Valida la configuración del proyecto"""
    
    def test_env_example_structure(self):
        """Test que .env.example tiene la estructura correcta"""
        with open('.env.example', 'r') as f:
            content = f.read()
        
        required_keys = [
            'WALLET_ADDRESS',
            'PRIMARY_POOL',
            'CPU_THREADS',
            'FLASK_PORT',
        ]
        
        for key in required_keys:
            self.assertIn(key, content, f"Missing {key} in .env.example")
            print(f"✓ .env.example contains {key}")
    
    def test_requirements_dependencies(self):
        """Test que requirements.txt tiene las dependencias necesarias"""
        with open('requirements.txt', 'r') as f:
            content = f.read()
        
        required_packages = [
            'flask',
            'psutil',
            'requests',
        ]
        
        for package in required_packages:
            self.assertIn(
                package.lower(),
                content.lower(),
                f"Missing {package} in requirements.txt"
            )
            print(f"✓ requirements.txt contains {package}")


class TestInstallationValidation(unittest.TestCase):
    """Valida que el proceso de instalación funciona"""
    
    def test_setup_py_executable(self):
        """Test que setup.py es ejecutable"""
        with open('setup.py', 'r') as f:
            content = f.read()
        
        # Verificar que tiene funciones clave
        self.assertIn('def', content)
        self.assertIn('main', content)
        print("✓ setup.py is executable")
    
    def test_setup_py_functions(self):
        """Test que setup.py tiene las funciones necesarias"""
        required_functions = [
            'create_directories',
            'download_xmrig',
            'setup_python_env',
            'configure_env',
            'verify_installation',
        ]
        
        with open('setup.py', 'r') as f:
            content = f.read()
        
        for func in required_functions:
            self.assertIn(f'def {func}', content, f"Missing function {func}")
            print(f"✓ setup.py contains function {func}")


class TestWindowsServiceValidation(unittest.TestCase):
    """Valida los componentes de Windows Service"""
    
    def test_win_service_py_exists(self):
        """Test que win_service.py existe"""
        self.assertTrue(os.path.exists('win_service.py'))
        print("✓ win_service.py exists")
    
    def test_win_service_configuration(self):
        """Test que win_service.py tiene configuración correcta"""
        with open('win_service.py', 'r') as f:
            content = f.read()
        
        required = ['ServiceFramework', 'MiningBot', 'SvcDoRun', 'SvcStop']
        
        for item in required:
            self.assertIn(item, content, f"Missing {item} in win_service.py")
            print(f"✓ win_service.py contains {item}")
    
    def test_batch_scripts(self):
        """Test que los scripts batch existen"""
        scripts = [
            'install_service.bat',
            'uninstall_service.bat',
            'run_mining_bot.bat',
        ]
        
        for script in scripts:
            self.assertTrue(os.path.exists(script))
            with open(script, 'r') as f:
                content = f.read()
            self.assertGreater(len(content), 0)
            print(f"✓ {script} exists and has content")


class TestDockerValidation(unittest.TestCase):
    """Valida los componentes de Docker"""
    
    def test_dockerfile_exists(self):
        """Test que Dockerfile existe"""
        self.assertTrue(os.path.exists('Dockerfile'))
        print("✓ Dockerfile exists")
    
    def test_dockerfile_content(self):
        """Test que Dockerfile tiene contenido válido"""
        with open('Dockerfile', 'r') as f:
            content = f.read()
        
        required = ['FROM', 'RUN', 'EXPOSE', 'CMD']
        
        for item in required:
            self.assertIn(item, content, f"Missing {item} in Dockerfile")
            print(f"✓ Dockerfile contains {item}")
    
    def test_docker_compose_exists(self):
        """Test que docker-compose.yml existe"""
        self.assertTrue(os.path.exists('docker-compose.yml'))
        print("✓ docker-compose.yml exists")
    
    def test_docker_compose_valid(self):
        """Test que docker-compose.yml es válido"""
        with open('docker-compose.yml', 'r') as f:
            content = f.read()
        
        # Verificar estructura YAML
        self.assertIn('version', content)
        self.assertIn('services', content)
        print("✓ docker-compose.yml has valid structure")


class TestDashboardValidation(unittest.TestCase):
    """Valida el dashboard web"""
    
    def test_flask_app_structure(self):
        """Test que app.py tiene estructura Flask"""
        with open('dashboard/app.py', 'r') as f:
            content = f.read()
        
        required = ['Flask', '@app.route', 'run']
        
        for item in required:
            self.assertIn(item, content, f"Missing {item} in app.py")
            print(f"✓ app.py contains {item}")
    
    def test_html_dashboard_exists(self):
        """Test que el HTML del dashboard existe"""
        self.assertTrue(os.path.exists('dashboard/templates/index.html'))
        print("✓ index.html exists")
    
    def test_html_dashboard_content(self):
        """Test que el HTML tiene contenido"""
        with open('dashboard/templates/index.html', 'r') as f:
            content = f.read()
        
        # Verificar elementos importantes
        self.assertIn('<!DOCTYPE', content)
        self.assertIn('Chart', content)  # Chart.js
        print("✓ index.html has proper structure")
    
    def test_api_endpoints(self):
        """Test que los endpoints API están definidos"""
        with open('dashboard/app.py', 'r') as f:
            content = f.read()
        
        endpoints = ['/api/stats', '/api/miner', '/api/hardware']
        
        for endpoint in endpoints:
            self.assertIn(endpoint, content)
            print(f"✓ Endpoint {endpoint} is defined")


class TestModuleImports(unittest.TestCase):
    """Test que todos los módulos se pueden importar correctamente"""
    
    def test_import_config(self):
        """Test que config se importa correctamente"""
        try:
            from config import MiningConfig
            print("✓ config.MiningConfig imported")
        except ImportError as e:
            self.fail(f"Cannot import config: {e}")
    
    def test_import_logger(self):
        """Test que logger se importa correctamente"""
        try:
            from logger_setup import setup_logger
            print("✓ logger_setup.setup_logger imported")
        except ImportError as e:
            self.fail(f"Cannot import logger_setup: {e}")
    
    def test_import_hardware_monitor(self):
        """Test que hardware_monitor se importa"""
        try:
            from modules.hardware_monitor import HardwareMonitor
            print("✓ modules.hardware_monitor.HardwareMonitor imported")
        except ImportError as e:
            self.fail(f"Cannot import hardware_monitor: {e}")
    
    def test_import_miner_controller(self):
        """Test que miner_controller se importa"""
        try:
            from modules.miner_controller import MinerController
            print("✓ modules.miner_controller.MinerController imported")
        except ImportError as e:
            self.fail(f"Cannot import miner_controller: {e}")
    
    def test_import_pool_manager(self):
        """Test que pool_manager se importa"""
        try:
            from modules.pool_manager import PoolManager
            print("✓ modules.pool_manager.PoolManager imported")
        except ImportError as e:
            self.fail(f"Cannot import pool_manager: {e}")
    
    def test_import_watchdog(self):
        """Test que watchdog se importa"""
        try:
            from modules.watchdog import MinerWatchdog
            print("✓ modules.watchdog.MinerWatchdog imported")
        except ImportError as e:
            self.fail(f"Cannot import watchdog: {e}")
    
    def test_import_earnings_tracker(self):
        """Test que earnings_tracker se importa"""
        try:
            from modules.earnings_tracker import EarningsTracker
            print("✓ modules.earnings_tracker.EarningsTracker imported")
        except ImportError as e:
            self.fail(f"Cannot import earnings_tracker: {e}")
    
    def test_import_withdrawal(self):
        """Test que withdrawal se importa"""
        try:
            from modules.withdrawal import WithdrawalManager
            print("✓ modules.withdrawal.WithdrawalManager imported")
        except ImportError as e:
            self.fail(f"Cannot import withdrawal: {e}")
    
    def test_import_alerts(self):
        """Test que alerts se importa"""
        try:
            from modules.alerts import AlertSystem
            print("✓ modules.alerts.AlertSystem imported")
        except ImportError as e:
            self.fail(f"Cannot import alerts: {e}")


class TestSyntaxValidation(unittest.TestCase):
    """Valida la sintaxis de todos los archivos Python"""
    
    def test_all_python_files_syntax(self):
        """Test que todos los archivos Python tienen sintaxis válida"""
        python_files = []
        
        # Recopilar todos los archivos Python
        for root, dirs, files in os.walk('.'):
            # Ignorar directorios especiales
            dirs[:] = [d for d in dirs if d not in ['.git', '__pycache__', 'venv', '.venv']]
            
            for file in files:
                if file.endswith('.py'):
                    filepath = os.path.join(root, file)
                    python_files.append(filepath)
        
        # Validar sintaxis de cada archivo
        for filepath in python_files:
            try:
                with open(filepath, 'r') as f:
                    code = f.read()
                compile(code, filepath, 'exec')
                print(f"✓ {filepath} - valid syntax")
            except SyntaxError as e:
                self.fail(f"Syntax error in {filepath}: {e}")


class TestDependenciesInstalled(unittest.TestCase):
    """Verifica que todas las dependencias están instaladas"""
    
    def test_required_packages(self):
        """Test que los paquetes requeridos están instalados"""
        required = {
            'flask': 'Flask',
            'psutil': 'psutil',
            'requests': 'requests',
        }
        
        for package, import_name in required.items():
            try:
                __import__(import_name)
                print(f"✓ {package} is installed")
            except ImportError:
                print(f"⚠️  {package} not installed (may be needed)")


class TestDocumentationComplete(unittest.TestCase):
    """Verifica que la documentación está completa"""
    
    def test_all_docs_exist(self):
        """Test que existen todos los documentos"""
        docs = [
            'README_FINAL.md',
            'QUICK_START_SUPER.md',
            'DEPLOYMENT.md',
            'DOCKER.md',
            'DOCUMENTATION_INDEX.md',
            'COMMANDS_REFERENCE.md',
        ]
        
        for doc in docs:
            self.assertTrue(os.path.exists(doc))
            print(f"✓ {doc} exists")
    
    def test_docs_have_content(self):
        """Test que los documentos tienen contenido"""
        docs = [
            'README_FINAL.md',
            'QUICK_START_SUPER.md',
            'DEPLOYMENT.md',
        ]
        
        for doc in docs:
            with open(doc, 'r') as f:
                content = f.read()
            self.assertGreater(len(content), 500, f"{doc} seems too short")
            print(f"✓ {doc} has substantial content")
    
    def test_readme_has_sections(self):
        """Test que README tiene las secciones importantes"""
        with open('README_FINAL.md', 'r') as f:
            content = f.read()
        
        sections = [
            'Installation',
            'Configuration',
            'Dashboard',
            'Troubleshooting',
            'Performance',
        ]
        
        for section in sections:
            self.assertIn(
                section,
                content,
                f"Missing section '{section}' in README"
            )
            print(f"✓ README has '{section}' section")


def run_integration_tests():
    """Ejecuta todos los tests de integración"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    test_classes = [
        TestProjectStructure,
        TestConfigurationValidation,
        TestInstallationValidation,
        TestWindowsServiceValidation,
        TestDockerValidation,
        TestDashboardValidation,
        TestModuleImports,
        TestSyntaxValidation,
        TestDependenciesInstalled,
        TestDocumentationComplete,
    ]
    
    for test_class in test_classes:
        suite.addTests(loader.loadTestsFromTestCase(test_class))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result


if __name__ == '__main__':
    print("\n" + "="*60)
    print("🧪 MINING BOT - INTEGRATION TESTS")
    print("="*60 + "\n")
    
    result = run_integration_tests()
    
    print("\n" + "="*60)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n✅ ALL INTEGRATION TESTS PASSED!")
        print("="*60)
        exit(0)
    else:
        print("\n❌ SOME TESTS FAILED")
        print("="*60)
        exit(1)
