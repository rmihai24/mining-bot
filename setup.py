#!/usr/bin/env python3
"""
Auto-setup script for Mining Bot
Downloads and configures XMRig automatically
"""

import os
import sys
import zipfile
import tarfile
import subprocess
import platform
from pathlib import Path
from urllib.request import urlopen
from typing import Optional

# Color codes for terminal
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_header(msg):
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*60}")
    print(f"  {msg}")
    print(f"{'='*60}{Colors.ENDC}\n")

def print_success(msg):
    print(f"{Colors.GREEN}✅ {msg}{Colors.ENDC}")

def print_error(msg):
    print(f"{Colors.RED}❌ {msg}{Colors.ENDC}")

def print_info(msg):
    print(f"{Colors.BLUE}ℹ️  {msg}{Colors.ENDC}")

def print_warning(msg):
    print(f"{Colors.YELLOW}⚠️  {msg}{Colors.ENDC}")

class MiningBotSetup:
    """Setup and configuration for mining bot"""
    
    def __init__(self):
        self.base_dir = Path(__file__).parent
        self.xmrig_dir = self.base_dir / 'xmrig'
        self.system = platform.system()  # Windows, Linux, Darwin
        
    def run(self):
        """Run full setup"""
        print_header("🚀 Mining Bot Setup")
        
        print_info(f"System: {self.system}")
        print_info(f"Base directory: {self.base_dir}")
        
        # Steps
        steps = [
            ("Create directories", self.create_directories),
            ("Download XMRig", self.download_xmrig),
            ("Setup Python environment", self.setup_python_env),
            ("Configure .env file", self.configure_env),
            ("Verify installation", self.verify_installation),
        ]
        
        failed = False
        for step_name, step_func in steps:
            try:
                print_info(f"Running: {step_name}...")
                if step_func():
                    print_success(step_name)
                else:
                    print_warning(f"Skipped: {step_name}")
            except Exception as e:
                print_error(f"{step_name}: {e}")
                failed = True
        
        if not failed:
            print_success("Setup completed!")
            self.print_next_steps()
        else:
            print_error("Setup encountered some errors. Check above for details.")
            sys.exit(1)
    
    def create_directories(self) -> bool:
        """Create necessary directories"""
        dirs = [
            self.xmrig_dir,
            self.base_dir / 'logs',
            self.base_dir / 'dashboard' / 'static',
        ]
        
        for dir_path in dirs:
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"  Created: {dir_path}")
        
        return True
    
    def download_xmrig(self) -> bool:
        """Download and extract XMRig"""
        if (self.xmrig_dir / 'xmrig.exe').exists() or (self.xmrig_dir / 'xmrig').exists():
            print_warning("XMRig already exists, skipping download")
            return True
        
        try:
            if self.system == 'Windows':
                return self._download_xmrig_windows()
            elif self.system == 'Linux':
                return self._download_xmrig_linux()
            elif self.system == 'Darwin':
                return self._download_xmrig_macos()
            else:
                print_error(f"Unsupported system: {self.system}")
                return False
        
        except Exception as e:
            print_error(f"Download failed: {e}")
            return False
    
    def _download_xmrig_windows(self) -> bool:
        """Download XMRig for Windows"""
        print("  Downloading XMRig for Windows...")
        
        url = "https://github.com/xmrig/xmrig/releases/download/v6.20.0/xmrig-6.20.0-msvc-win64.zip"
        zip_path = self.base_dir / 'xmrig.zip'
        
        try:
            self._download_file(url, zip_path)
            print("  Extracting...")
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(self.xmrig_dir)
            
            # Move files up one level
            extracted_dir = self.xmrig_dir / 'xmrig-6.20.0-msvc-win64'
            if extracted_dir.exists():
                for file in extracted_dir.iterdir():
                    file.rename(self.xmrig_dir / file.name)
                extracted_dir.rmdir()
            
            zip_path.unlink()
            return True
        
        except Exception as e:
            print_error(f"Windows XMRig download failed: {e}")
            return False
    
    def _download_xmrig_linux(self) -> bool:
        """Download XMRig for Linux"""
        print("  Downloading XMRig for Linux...")
        
        url = "https://github.com/xmrig/xmrig/releases/download/v6.20.0/xmrig-6.20.0-linux-x64.tar.gz"
        tar_path = self.base_dir / 'xmrig.tar.gz'
        
        try:
            self._download_file(url, tar_path)
            print("  Extracting...")
            
            with tarfile.open(tar_path, 'r:gz') as tar_ref:
                tar_ref.extractall(self.xmrig_dir)
            
            # Move files up one level
            extracted_dir = self.xmrig_dir / 'xmrig-6.20.0'
            if extracted_dir.exists():
                for file in extracted_dir.iterdir():
                    file.rename(self.xmrig_dir / file.name)
                extracted_dir.rmdir()
            
            tar_path.unlink()
            
            # Make executable
            xmrig_bin = self.xmrig_dir / 'xmrig'
            xmrig_bin.chmod(0o755)
            
            return True
        
        except Exception as e:
            print_error(f"Linux XMRig download failed: {e}")
            return False
    
    def _download_xmrig_macos(self) -> bool:
        """Download XMRig for macOS"""
        print("  Downloading XMRig for macOS...")
        
        url = "https://github.com/xmrig/xmrig/releases/download/v6.20.0/xmrig-6.20.0-macos-x64.tar.gz"
        tar_path = self.base_dir / 'xmrig.tar.gz'
        
        try:
            self._download_file(url, tar_path)
            print("  Extracting...")
            
            with tarfile.open(tar_path, 'r:gz') as tar_ref:
                tar_ref.extractall(self.xmrig_dir)
            
            # Move files up one level
            extracted_dir = self.xmrig_dir / 'xmrig-6.20.0'
            if extracted_dir.exists():
                for file in extracted_dir.iterdir():
                    file.rename(self.xmrig_dir / file.name)
                extracted_dir.rmdir()
            
            tar_path.unlink()
            
            # Make executable
            xmrig_bin = self.xmrig_dir / 'xmrig'
            xmrig_bin.chmod(0o755)
            
            return True
        
        except Exception as e:
            print_error(f"macOS XMRig download failed: {e}")
            return False
    
    @staticmethod
    def _download_file(url: str, filepath: Path):
        """Download file with progress"""
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        with urlopen(url) as response:
            total_size = int(response.headers.get('content-length', 0))
            downloaded = 0
            chunk_size = 8192
            
            with open(filepath, 'wb') as f:
                while True:
                    chunk = response.read(chunk_size)
                    if not chunk:
                        break
                    
                    f.write(chunk)
                    downloaded += len(chunk)
                    
                    if total_size > 0:
                        percent = (downloaded / total_size) * 100
                        print(f"    Download: {percent:.1f}% ({downloaded/1024/1024:.1f}MB)", end='\r')
        
        print()  # New line after progress
    
    def setup_python_env(self) -> bool:
        """Setup Python virtual environment"""
        venv_dir = self.base_dir / 'venv'
        
        if venv_dir.exists():
            print_warning("Virtual environment already exists")
            return True
        
        try:
            print("  Creating virtual environment...")
            subprocess.run([sys.executable, '-m', 'venv', str(venv_dir)], check=True)
            
            # Install requirements
            print("  Installing dependencies...")
            if self.system == 'Windows':
                pip_exe = venv_dir / 'Scripts' / 'pip.exe'
            else:
                pip_exe = venv_dir / 'bin' / 'pip'
            
            requirements = self.base_dir / 'requirements.txt'
            if requirements.exists():
                subprocess.run([str(pip_exe), 'install', '-r', str(requirements)], check=True)
            
            return True
        
        except Exception as e:
            print_error(f"Python setup failed: {e}")
            return False
    
    def configure_env(self) -> bool:
        """Configure .env file"""
        env_file = self.base_dir / '.env'
        env_example = self.base_dir / '.env.example'
        
        if env_file.exists():
            print_warning(".env file already exists, skipping")
            return True
        
        if env_example.exists():
            # Copy example to .env
            env_file.write_text(env_example.read_text())
            print("  Created .env from .env.example")
            
            # Prompt for wallet
            print("\n" + "="*60)
            print("⚠️  IMPORTANT: Configure your wallet address in .env")
            print("="*60)
            print("\nEdit .env and add your Monero wallet:")
            print(f"  File: {env_file}")
            print("\nRequired settings:")
            print("  - WALLET_ADDRESS=your_monero_wallet_here")
            print("  - PRIMARY_POOL=pool.supportxmr.com:3333")
            print("  - XMRIG_PATH=./xmrig/xmrig\n")
            
            return True
        else:
            print_warning(".env.example not found")
            return False
    
    def verify_installation(self) -> bool:
        """Verify all components are installed"""
        checks = [
            ("XMRig binary", self._check_xmrig),
            ("Python dependencies", self._check_dependencies),
            (".env configuration", self._check_env),
        ]
        
        all_ok = True
        for check_name, check_func in checks:
            try:
                if check_func():
                    print(f"  ✅ {check_name}")
                else:
                    print(f"  ❌ {check_name}")
                    all_ok = False
            except Exception as e:
                print(f"  ❌ {check_name}: {e}")
                all_ok = False
        
        return all_ok
    
    def _check_xmrig(self) -> bool:
        """Check if XMRig is installed"""
        if self.system == 'Windows':
            return (self.xmrig_dir / 'xmrig.exe').exists()
        else:
            xmrig = self.xmrig_dir / 'xmrig'
            return xmrig.exists() and os.access(xmrig, os.X_OK)
    
    def _check_dependencies(self) -> bool:
        """Check if Python dependencies are installed"""
        try:
            import flask
            import psutil
            import requests
            return True
        except ImportError:
            return False
    
    def _check_env(self) -> bool:
        """Check if .env is configured"""
        env_file = self.base_dir / '.env'
        if not env_file.exists():
            return False
        
        content = env_file.read_text()
        return 'WALLET_ADDRESS=' in content and 'your_wallet_here' not in content
    
    def print_next_steps(self):
        """Print next steps"""
        print_header("🎉 Setup Complete! Next Steps:")
        
        print(f"\n1️⃣  Edit Configuration:")
        print(f"   {self.base_dir / '.env'}")
        print(f"   Add your Monero wallet address")
        
        print(f"\n2️⃣  Activate Virtual Environment:")
        if self.system == 'Windows':
            print(f"   {self.base_dir / 'venv' / 'Scripts' / 'activate.bat'}")
        else:
            print(f"   source {self.base_dir / 'venv' / 'bin' / 'activate'}")
        
        print(f"\n3️⃣  Run Mining Bot:")
        print(f"   python main.py")
        
        print(f"\n4️⃣  Access Dashboard:")
        print(f"   http://localhost:5000")
        
        print(f"\n5️⃣  Monitor Pool:")
        print(f"   https://supportxmr.com/dashboard")
        print(f"   (Enter your wallet address)")
        
        print(f"\n{'='*60}")
        print(f"Happy mining! ⛏️")
        print(f"{'='*60}\n")


def main():
    """Main entry point"""
    try:
        setup = MiningBotSetup()
        setup.run()
    except KeyboardInterrupt:
        print_error("\nSetup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
