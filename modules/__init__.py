"""
Mining Bot - Core Modules
Main module package for Mining Bot functionality
"""

__version__ = "1.0.0"
__author__ = "Mining Bot Team"

# Import all modules for convenience
from . import hardware_monitor
from . import miner_controller
from . import pool_manager
from . import watchdog
from . import earnings_tracker
from . import withdrawal
from . import alerts

__all__ = [
    'hardware_monitor',
    'miner_controller',
    'pool_manager',
    'watchdog',
    'earnings_tracker',
    'withdrawal',
    'alerts',
]
