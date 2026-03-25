"""
Withdrawal Module
Handles automatic withdrawal of mining earnings
"""

import logging
from typing import Dict
from config import MiningConfig

logger = logging.getLogger('mining_bot')


class WithdrawalManager:
    """Manage withdrawal of earned XMR"""
    
    def __init__(self):
        """Initialize withdrawal manager"""
        self.config = MiningConfig()
        self.logger = logger
        self.withdrawal_threshold = 0.01  # 0.01 XMR
        self.withdrawal_enabled = getattr(self.config, 'withdrawal_enabled', False)
    
    def check_and_process(self, current_balance: float) -> Dict:
        """Check if withdrawal is needed and process it
        
        Args:
            current_balance: Current balance in XMR
            
        Returns:
            Dictionary with withdrawal result
        """
        result = {
            'withdrawal_triggered': False,
            'balance': current_balance,
            'reason': 'Balance below threshold',
        }
        
        if current_balance >= self.withdrawal_threshold and self.withdrawal_enabled:
            result['withdrawal_triggered'] = True
            result['reason'] = f'Balance {current_balance} XMR >= threshold {self.withdrawal_threshold} XMR'
            self.logger.info(f"Withdrawal triggered: {current_balance} XMR")
        
        return result
    
    def _get_balance(self) -> float:
        """Get current balance from pool
        
        Returns:
            Balance in XMR
        """
        # This would normally contact the pool API
        return 0.0
    
    def dry_run(self) -> Dict:
        """Perform dry run without actually withdrawing
        
        Returns:
            Dictionary with what would be withdrawn
        """
        balance = self._get_balance()
        
        return {
            'dry_run': True,
            'would_withdraw': balance >= self.withdrawal_threshold,
            'balance': balance,
            'threshold': self.withdrawal_threshold,
        }
