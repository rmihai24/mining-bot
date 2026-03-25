"""
Windows Service wrapper for Mining Bot
Allows running mining bot as a Windows Service
"""

import sys
import os
import threading
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

try:
    import win32serviceutil
    import win32service
    import win32event
    import servicemanager
except ImportError:
    print("ERROR: pywin32 is required for Windows service support")
    print("Install with: pip install pywin32")
    sys.exit(1)

from main import MiningBotOrchestrator


class MiningBotService(win32serviceutil.ServiceFramework):
    """Mining Bot Windows Service"""
    
    _svc_name_ = "MiningBot"
    _svc_display_name_ = "Mining Bot - Monero Miner"
    _svc_description_ = "Automated Monero mining with XMRig integration"
    
    def __init__(self, args):
        win32serviceutil.ServiceFramework.__init__(self, args)
        self.isAlive = True
        self.bot = None
        self.bot_thread = None
    
    def SvcStop(self):
        """Stop service"""
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        self.isAlive = False
        
        if self.bot:
            self.bot.shutdown()
        
        self.ReportServiceStatus(win32service.SERVICE_STOPPED)
    
    def SvcDoRun(self):
        """Run service"""
        self.ReportServiceStatus(win32service.SERVICE_START_PENDING)
        
        try:
            # Start mining bot in separate thread
            self.bot = MiningBotOrchestrator()
            self.bot_thread = threading.Thread(target=self.bot.run, daemon=False)
            self.bot_thread.start()
            
            self.ReportServiceStatus(win32service.SERVICE_RUNNING)
            
            # Wait for stop signal
            while self.isAlive:
                win32event.WaitForMultipleObjects(
                    (self.hWaitStop,),
                    False,
                    5000
                )
        
        except Exception as e:
            servicemanager.LogMsg(
                servicemanager.EVENTLOG_ERROR_TYPE,
                servicemanager.PYS_SYSTEM_EXIT,
                (f"Mining Bot Error: {e}",)
            )
            self.SvcStop()


def main():
    """Main entry point"""
    if len(sys.argv) == 1:
        # Run service
        servicemanager.Initialize()
        servicemanager.PrepareToHostSingle(MiningBotService)
        servicemanager.StartServiceCtrlDispatcher()
    else:
        # Handle command line arguments
        win32serviceutil.HandleCommandLine(MiningBotService)


if __name__ == '__main__':
    main()
