"""
Earnings Tracker Module
Tracks mining earnings and maintains historical data
"""

import sqlite3
import logging
from typing import Dict, List, Optional
from datetime import datetime
import requests

from config import MiningConfig

logger = logging.getLogger('mining_bot')


class EarningsTracker:
    """Track mining earnings in SQLite database"""
    
    def __init__(self, db_path: str = 'earnings.db'):
        """Initialize earnings tracker
        
        Args:
            db_path: Path to SQLite database
        """
        self.db_path = db_path
        self.logger = logger
        self.wallet = MiningConfig.WALLET_ADDRESS
        self._init_database()

    def _get_pool_stats(self) -> Optional[Dict[str, float]]:
        """Get current pool stats from SupportXMR API."""
        try:
            url = f"https://supportxmr.com/api/miner/{self.wallet}/stats"
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    'balance': data.get('balance', 0) / 1e12,
                    'hashrate': float(data.get('hashrate', 0) or 0),
                    'pool': 'supportxmr',
                }
        except Exception as e:
            self.logger.debug(f"Error fetching pool stats: {e}")
        return None
    
    def _init_database(self):
        """Initialize database schema"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Create tables if they don't exist
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS earnings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    balance REAL,
                    hashrate REAL,
                    pool TEXT,
                    pool_data TEXT
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS daily_summary (
                    date DATE PRIMARY KEY,
                    earnings REAL,
                    hashrate_avg REAL,
                    uptime_hours REAL
                )
            ''')
            
            conn.commit()
            conn.close()
            self.logger.info("Earnings database initialized")
        except Exception as e:
            self.logger.error(f"Error initializing database: {e}")
    
    def update_earnings(self, balance: Optional[float] = None, hashrate: Optional[float] = None, pool: str = "supportxmr") -> bool:
        """Update earnings record
        
        Args:
            balance: Current balance in XMR
            hashrate: Current hashrate in H/s
            pool: Pool name
            
        Returns:
            True if successful
        """
        try:
            if balance is None or hashrate is None:
                stats = self._get_pool_stats()
                if not stats:
                    return False
                balance = stats['balance']
                hashrate = stats['hashrate']
                pool = stats['pool']

            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO earnings (balance, hashrate, pool)
                VALUES (?, ?, ?)
            ''', (balance, hashrate, pool))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            self.logger.error(f"Error updating earnings: {e}")
            return False
    
    def get_daily_earnings(self) -> Dict:
        """Get today's earnings
        
        Returns:
            Dictionary with daily earnings info
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT
                    COUNT(*) as records,
                    AVG(balance) as avg_balance,
                    MAX(balance) as max_balance,
                    AVG(hashrate) as avg_hashrate
                FROM earnings
                WHERE DATE(timestamp) = DATE('now')
            ''')
            
            result = cursor.fetchone()
            conn.close()
            
            return {
                'records': result[0] if result else 0,
                'avg_balance': result[1] if result and result[1] else 0,
                'max_balance': result[2] if result and result[2] else 0,
                'avg_hashrate': result[3] if result and result[3] else 0,
            }
        except Exception as e:
            self.logger.error(f"Error getting daily earnings: {e}")
            return {}
    
    def get_lifetime_stats(self) -> Dict:
        """Get lifetime statistics
        
        Returns:
            Dictionary with lifetime stats
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT
                    MAX(balance) as max_balance,
                    COUNT(*) as total_records,
                    AVG(hashrate) as avg_hashrate
                FROM earnings
            ''')
            
            result = cursor.fetchone()
            conn.close()
            
            return {
                'total_earned': result[0] if result and result[0] else 0,
                'total_records': result[1] if result else 0,
                'avg_hashrate': result[2] if result and result[2] else 0,
            }
        except Exception as e:
            self.logger.error(f"Error getting lifetime stats: {e}")
            return {}
