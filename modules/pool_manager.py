"""
Pool Manager Module
Manages mining pool connections and failover logic
"""

import socket
import logging
import requests
from typing import Optional, Dict
from config import MiningConfig

logger = logging.getLogger('mining_bot')


class PoolManager:
    """Manage mining pool connections"""
    
    def __init__(self):
        """Initialize pool manager"""
        self.config = MiningConfig()
        self.primary_pool = self.config.primary_pool
        self.secondary_pool = self.config.secondary_pool
        self.current_pool = self.primary_pool
        self.logger = logger
    
    def is_pool_reachable(self, pool_url: Optional[str] = None) -> bool:
        """Check if pool is reachable
        
        Args:
            pool_url: Pool URL to check, defaults to current pool
            
        Returns:
            True if reachable
        """
        if pool_url is None:
            pool_url = self.current_pool
        
        try:
            host, port = pool_url.split(':')
            port = int(port)
            
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            result = sock.connect_ex((host, port))
            sock.close()
            
            return result == 0
        except Exception as e:
            self.logger.debug(f"Pool reachability check failed: {e}")
            return False
    
    def check_pool_health(self) -> Dict:
        """Check pool health status
        
        Returns:
            Dictionary with pool health info
        """
        health = {
            'primary_reachable': self.is_pool_reachable(self.primary_pool),
            'secondary_reachable': self.is_pool_reachable(self.secondary_pool),
            'current_pool': self.current_pool,
            'failover_active': False,
        }
        
        # Check if failover is needed
        if not health['primary_reachable'] and health['secondary_reachable']:
            self.check_failover()
            health['current_pool'] = self.current_pool
            health['failover_active'] = True
        
        return health
    
    def check_failover(self) -> bool:
        """Check and perform failover if needed
        
        Returns:
            True if failover occurred
        """
        if not self.is_pool_reachable(self.current_pool):
            self.logger.warning(f"Current pool unreachable: {self.current_pool}")
            
            # Try primary
            if self.is_pool_reachable(self.primary_pool):
                self.current_pool = self.primary_pool
                self.logger.info(f"Switched to primary pool: {self.primary_pool}")
                return True
            
            # Try secondary
            if self.is_pool_reachable(self.secondary_pool):
                self.current_pool = self.secondary_pool
                self.logger.info(f"Switched to secondary pool: {self.secondary_pool}")
                return True
        
        return False
    
    def get_pool_stats(self) -> Dict:
        """Get pool statistics
        
        Returns:
            Dictionary with pool stats
        """
        stats = {
            'pool': self.current_pool,
            'miners': 0,
            'hashrate': 0,
            'difficulty': 0,
            'last_update': None,
        }
        
        return stats
