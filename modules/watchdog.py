"""
Watchdog Module
Monitors miner health and auto-restarts on failure
"""

import logging
import time
from typing import Dict, Optional
from modules.miner_controller import MinerController

logger = logging.getLogger('mining_bot')


class MinerWatchdog:
    """Watchdog for miner health monitoring"""
    
    def __init__(self, miner_controller: Optional[MinerController] = None):
        """Initialize watchdog"""
        self.miner_controller = miner_controller if miner_controller is not None else MinerController()
        self.logger = logger
        self.consecutive_zero_hashrate = 0
        self.last_restart = None
        self.restart_count = 0
    
    def check(self) -> Dict:
        """Check miner health
        
        Returns:
            Dictionary with watchdog status
        """
        status = {
            'miner_running': self.miner_controller.is_running(),
            'hashrate': 0,
            'restart_needed': False,
            'restart_reason': None,
        }
        
        # If not running, start it
        if not status['miner_running']:
            self.logger.warning("Miner not running, attempting restart")
            self.miner_controller.start()
            self.restart_count += 1
            status['restart_needed'] = True
            status['restart_reason'] = 'Process not running'
        
        return status
    
    def get_stats(self) -> Dict:
        """Get watchdog statistics
        
        Returns:
            Dictionary with watchdog stats
        """
        return {
            'restart_count': self.restart_count,
            'consecutive_zero_hashrate': self.consecutive_zero_hashrate,
            'last_restart': self.last_restart,
        }
