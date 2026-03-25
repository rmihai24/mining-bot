"""
Alerts Module
Handles alert system for mining bot
"""

import logging
import smtplib
from typing import Dict, Optional
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import MiningConfig

logger = logging.getLogger('mining_bot')


class AlertSystem:
    """Send alerts for various mining events"""
    
    def __init__(self):
        """Initialize alert system"""
        self.config = MiningConfig()
        self.logger = logger
        self.email_enabled = getattr(self.config, 'email_enabled', False)
        self.email_config = getattr(self.config, 'email_config', '')
    
    def send_thermal_alert(self, temperature: float, threshold: float = 85) -> bool:
        """Send thermal alert
        
        Args:
            temperature: Current temperature
            threshold: Temperature threshold
            
        Returns:
            True if sent successfully
        """
        if temperature > threshold:
            message = f"🌡️  THERMAL ALERT: CPU temperature {temperature}°C exceeds threshold {threshold}°C"
            self.logger.warning(message)
            
            if self.email_enabled:
                self._send_email("Thermal Alert", message)
            
            return True
        
        return False
    
    def send_connectivity_alert(self, pool: str) -> bool:
        """Send pool connectivity alert
        
        Args:
            pool: Pool that lost connectivity
            
        Returns:
            True if sent successfully
        """
        message = f"🔴 CONNECTIVITY ALERT: Lost connection to {pool}"
        self.logger.warning(message)
        
        if self.email_enabled:
            self._send_email("Connectivity Alert", message)
        
        return True
    
    def send_hashrate_alert(self, hashrate: float) -> bool:
        """Send low hashrate alert
        
        Args:
            hashrate: Current hashrate
            
        Returns:
            True if sent successfully
        """
        if hashrate == 0:
            message = "⚠️  HASHRATE ALERT: Hashrate dropped to 0 H/s"
            self.logger.warning(message)
            
            if self.email_enabled:
                self._send_email("Hashrate Alert", message)
            
            return True
        
        return False
    
    def send_miner_crash_alert(self) -> bool:
        """Send miner crashed alert
        
        Returns:
            True if sent successfully
        """
        message = "💥 MINER CRASH: Mining process has crashed"
        self.logger.error(message)
        
        if self.email_enabled:
            self._send_email("Miner Crash Alert", message)
        
        return True
    
    def _send_email(self, subject: str, message: str) -> bool:
        """Send email alert
        
        Args:
            subject: Email subject
            message: Email message
            
        Returns:
            True if sent successfully
        """
        if not self.email_config:
            return False
        
        try:
            # Parse email config: server:port:email:password
            parts = self.email_config.split(':', 3)
            if len(parts) != 4:
                self.logger.warning("Invalid ALERT_EMAIL format, disabling email alerts")
                self.email_enabled = False
                return False
            
            smtp_server, smtp_port, sender_email, sender_password = parts
            server, port, email, password = smtp_server, smtp_port, sender_email, sender_password
            port = int(port)
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = email
            msg['To'] = email
            msg['Subject'] = subject
            
            msg.attach(MIMEText(message, 'plain'))
            
            # Send email
            smtp_server = smtplib.SMTP(server, port)
            smtp_server.starttls()
            smtp_server.login(email, password)
            smtp_server.send_message(msg)
            smtp_server.quit()
            
            self.logger.info(f"Alert email sent: {subject}")
            return True
        
        except Exception as e:
            self.logger.error(f"Error sending email: {e}")
            return False
