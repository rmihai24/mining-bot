"""
Logger setup for Mining Bot
Configures rotating file and console logging
"""

import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

from config import MiningConfig


def setup_logger(name: str, log_dir: str = 'logs') -> logging.Logger:
    """
    Setup logger with file and console handlers
    
    Args:
        name: Logger name
        log_dir: Directory for log files
    
    Returns:
        Configured logger instance
    """
    # Create log directory if it doesn't exist
    Path(log_dir).mkdir(exist_ok=True)
    
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, MiningConfig.LOG_LEVEL, logging.INFO))
    
    # Prevent duplicate handlers
    if logger.handlers:
        return logger
    
    # Log file path
    log_file = Path(log_dir) / f'{name.lower()}.log'
    
    # File handler with rotation
    file_handler = RotatingFileHandler(
        str(log_file),
        maxBytes=MiningConfig.LOG_MAX_BYTES,
        backupCount=MiningConfig.LOG_BACKUP_COUNT,
        encoding='utf-8'
    )
    file_handler.setLevel(logging.DEBUG)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, MiningConfig.LOG_LEVEL, logging.INFO))
    
    # Formatter
    formatter = logging.Formatter(
        '[%(asctime)s] [%(name)s] [%(levelname)s] %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger
