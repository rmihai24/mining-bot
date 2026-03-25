"""
Hardware Monitor Module
Monitors CPU and GPU hardware metrics, temperatures, and performance
"""

import psutil
import logging
import os
import subprocess
from typing import Dict, Tuple

logger = logging.getLogger('mining_bot')


class HardwareMonitor:
    """Monitor system hardware metrics"""
    
    def __init__(self):
        """Initialize hardware monitor"""
        self.cpu_count = psutil.cpu_count(logical=False)
        self.cpu_count_logical = psutil.cpu_count(logical=True)
        self.logger = logger
    
    def get_metrics(self) -> Dict:
        """Get current hardware metrics
        
        Returns:
            Dict with CPU cores, temps, usage, etc.
        """
        metrics = {
            'cpu_cores': self.cpu_count,
            'cpu_cores_logical': self.cpu_count_logical,
            'cpu_usage_percent': psutil.cpu_percent(interval=1),
            'cpu_freq': psutil.cpu_freq().current if psutil.cpu_freq() else 0,
            'memory_total': psutil.virtual_memory().total,
            'memory_available': psutil.virtual_memory().available,
            'memory_percent': psutil.virtual_memory().percent,
            'cpu_temp': self._get_cpu_temperature(),
            'gpu_detected': self._detect_gpu(),
        }
        return metrics
    
    def _get_cpu_temperature(self) -> float:
        """Get CPU temperature
        
        Returns:
            Temperature in Celsius, or 0 if not available
        """
        try:
            temps = psutil.sensors_temperatures()
            if temps:
                for name, entries in temps.items():
                    for entry in entries:
                        return entry.current
            return 0.0
        except Exception as e:
            self.logger.debug(f"Could not read CPU temperature: {e}")
            return 0.0
    
    def _detect_gpu(self) -> Dict:
        """Detect GPU hardware
        
        Returns:
            Dict with GPU info or empty dict if none found
        """
        gpu_info = {}
        
        # Check for NVIDIA GPU
        try:
            result = subprocess.run(['nvidia-smi', '--query-gpu=name', '--format=csv,noheader'],
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                gpu_info['nvidia'] = result.stdout.strip()
        except Exception:
            pass
        
        # Check for AMD GPU
        try:
            result = subprocess.run(['rocm-smi', '--showproductname'],
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                gpu_info['amd'] = result.stdout.strip()
        except Exception:
            pass
        
        return gpu_info
    
    def check_thermal_alert(self) -> Tuple[bool, str]:
        """Check if thermal alert should be triggered
        
        Returns:
            Tuple of (has_alert, message)
        """
        max_temp = 85  # Celsius
        
        temp = self._get_cpu_temperature()
        if temp > max_temp:
            return (True, f"CPU temperature too high: {temp}°C")
        
        return (False, f"Temperature OK: {temp}°C")
    
    def should_throttle(self) -> bool:
        """Check if mining should be throttled
        
        Returns:
            True if should throttle, False otherwise
        """
        temp = self._get_cpu_temperature()
        return temp > 80
