"""
Configuration module for Mining Bot
Loads environment variables and provides centralized config
"""

import os
import re
from dotenv import load_dotenv
from pathlib import Path

# Load .env file
load_dotenv()


class MiningConfig:
    """Centralized configuration for mining bot"""
    
    # ====================
    # WALLET & POOLS
    # ====================
    WALLET_ADDRESS = os.getenv('WALLET_ADDRESS', '')
    PRIMARY_POOL = os.getenv('PRIMARY_POOL', 'pool.supportxmr.com:3333')
    SECONDARY_POOL = os.getenv('SECONDARY_POOL', 'xmrvsbeast.com:3333')
    WORKER_NAME = os.getenv('WORKER_NAME', 'bot_worker_01')
    
    # ====================
    # XMRIG PATHS
    # ====================
    XMRIG_PATH = os.getenv('XMRIG_PATH', './xmrig/xmrig')
    XMRIG_CONFIG = './xmrig_config.json'
    
    # ====================
    # THERMAL THRESHOLDS
    # ====================
    MAX_CPU_TEMP = int(os.getenv('MAX_CPU_TEMP', '80'))
    MAX_GPU_TEMP = int(os.getenv('MAX_GPU_TEMP', '83'))
    THERMAL_THROTTLE_TEMP = int(os.getenv('THERMAL_THROTTLE_TEMP', '75'))
    
    # ====================
    # INTERVALS & TIMINGS
    # ====================
    CHECK_INTERVAL_SECONDS = int(os.getenv('CHECK_INTERVAL_SECONDS', '60'))
    WATCHDOG_RESTART_HOURS = int(os.getenv('WATCHDOG_RESTART_HOURS', '6'))
    POOL_FAILOVER_CHECK_MINUTES = int(os.getenv('POOL_FAILOVER_CHECK_MINUTES', '5'))
    EARNINGS_CHECK_HOURS = int(os.getenv('EARNINGS_CHECK_HOURS', '1'))
    WITHDRAWAL_CHECK_HOURS = int(os.getenv('WITHDRAWAL_CHECK_HOURS', '24'))
    
    # ====================
    # WITHDRAWAL SETTINGS
    # ====================
    WITHDRAWAL_THRESHOLD_XMR = float(os.getenv('WITHDRAWAL_THRESHOLD_XMR', '0.01'))
    WITHDRAWAL_ENABLED = os.getenv('WITHDRAWAL_ENABLED', 'false').lower() == 'true'
    
    # ====================
    # ALERTS
    # ====================
    ALERT_EMAIL = os.getenv('ALERT_EMAIL', '')
    ALERT_HASHRATE_DROP_PERCENT = int(os.getenv('ALERT_HASHRATE_DROP_PERCENT', '80'))
    
    # ====================
    # FLASK DASHBOARD
    # ====================
    FLASK_PORT = int(os.getenv('FLASK_PORT', '5000'))
    FLASK_HOST = os.getenv('FLASK_HOST', '0.0.0.0')
    FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'false').lower() == 'true'
    
    # ====================
    # LOGGING
    # ====================
    LOG_DIR = 'logs'
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_MAX_BYTES = 10 * 1024 * 1024  # 10MB
    LOG_BACKUP_COUNT = 5
    
    # ====================
    # DATABASE
    # ====================
    DB_PATH = 'earnings.db'
    
    # ====================
    # HARDWARE
    # ====================
    USE_CPU = os.getenv('USE_CPU', 'true').lower() == 'true'
    USE_GPU = os.getenv('USE_GPU', 'false').lower() == 'true'
    GPU_DEVICES = os.getenv('GPU_DEVICES', '')  # comma-separated, e.g. "0,1"
    CPU_THREADS = os.getenv('CPU_THREADS', 'auto')
    
    def __init__(self):
        """Initialize config with lowercase aliases for tests"""
        # Create instance attributes with lowercase names
        self.wallet_address = self.WALLET_ADDRESS
        self.primary_pool = self.PRIMARY_POOL
        self.secondary_pool = self.SECONDARY_POOL
        self.worker_name = self.WORKER_NAME
        self.max_cpu_temp = self.MAX_CPU_TEMP
        self.max_gpu_temp = self.MAX_GPU_TEMP
        self.flask_port = self.FLASK_PORT
        self.use_cpu = self.USE_CPU
        self.use_gpu = self.USE_GPU
        self.cpu_threads = self.CPU_THREADS
    
    @classmethod
    def validate(cls):
        """Validate critical configuration"""
        errors = []
        
        if not cls.WALLET_ADDRESS or cls.WALLET_ADDRESS == '':
            errors.append("WALLET_ADDRESS not configured in .env")
        elif not re.match(r'^[48][1-9A-HJ-NP-Za-km-z]{94,105}$', cls.WALLET_ADDRESS):
            errors.append("WALLET_ADDRESS formato invalido")
        
        if not cls.PRIMARY_POOL:
            errors.append("PRIMARY_POOL not configured")
        
        # Create log directory if it doesn't exist
        Path(cls.LOG_DIR).mkdir(exist_ok=True)
        
        if errors:
            raise ValueError("Configuration errors:\n" + "\n".join(f"  - {e}" for e in errors))
        
        return True
    
    @classmethod
    def to_dict(cls):
        """Return config as dictionary"""
        return {
            'wallet': cls.WALLET_ADDRESS,
            'primary_pool': cls.PRIMARY_POOL,
            'secondary_pool': cls.SECONDARY_POOL,
            'worker_name': cls.WORKER_NAME,
            'max_cpu_temp': cls.MAX_CPU_TEMP,
            'max_gpu_temp': cls.MAX_GPU_TEMP,
            'check_interval': cls.CHECK_INTERVAL_SECONDS,
            'watchdog_restart_hours': cls.WATCHDOG_RESTART_HOURS,
            'withdrawal_threshold': cls.WITHDRAWAL_THRESHOLD_XMR,
            'withdrawal_enabled': cls.WITHDRAWAL_ENABLED,
            'use_cpu': cls.USE_CPU,
            'use_gpu': cls.USE_GPU,
        }
