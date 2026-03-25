#!/usr/bin/env python3
"""
Main entry point for Mining Bot
Orchestrates all modules: hardware monitor, miner controller, watchdog, dashboard
"""

import sys
import logging
import signal
import threading
import time
from typing import Optional
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from config import MiningConfig
from logger_setup import setup_logger

# Lazy imports (will be imported after config validation)
logger: Optional[logging.Logger] = None


class MiningBotOrchestrator:
    """Main orchestrator for mining bot"""
    
    def __init__(self):
        """Initialize mining bot"""
        global logger
        
        # Validate configuration
        try:
            MiningConfig.validate()
        except ValueError as e:
            print(f"❌ Configuration Error:\n{e}")
            sys.exit(1)
        
        # Setup logging
        logger = setup_logger('MiningBot', MiningConfig.LOG_DIR)
        logger.info("="*70)
        logger.info("🚀 MINING BOT STARTING")
        logger.info("="*70)
        logger.info(f"Wallet: {MiningConfig.WALLET_ADDRESS[:20]}...")
        logger.info(f"Primary Pool: {MiningConfig.PRIMARY_POOL}")
        logger.info(f"Worker: {MiningConfig.WORKER_NAME}")
        
        self.running = True
        self.miner = None
        self.pool_manager = None
        self.threads = []
        
    def setup_signal_handlers(self):
        """Setup graceful shutdown handlers"""
        def signal_handler(sig, frame):
            logger.warning(f"Received signal {sig}, shutting down gracefully...")
            self.shutdown()
        
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        logger.info("✅ Signal handlers registered")
    
    def start_hardware_monitor(self):
        """Start hardware monitoring thread"""
        try:
            from modules.hardware_monitor import HardwareMonitor
            monitor = HardwareMonitor()
            
            def monitor_loop():
                while self.running:
                    try:
                        metrics = monitor.get_metrics()
                        # Metrics stored in monitor object for dashboard access
                        time.sleep(5)
                    except Exception as e:
                        logger.error(f"Hardware monitor error: {e}")
                        time.sleep(10)
            
            thread = threading.Thread(target=monitor_loop, daemon=True, name="HardwareMonitor")
            thread.start()
            self.threads.append(thread)
            logger.info("✅ Hardware monitor started")
            return monitor
        except Exception as e:
            logger.error(f"Failed to start hardware monitor: {e}")
            return None
    
    def start_miner_controller(self):
        """Start miner controller"""
        try:
            from modules.miner_controller import MinerController
            miner = MinerController()
            
            # Start the miner
            if miner.start():
                logger.info("✅ Miner controller initialized and started")
                self.miner = miner
                return miner
            else:
                logger.error("Failed to start miner")
                return None
        except Exception as e:
            logger.error(f"Failed to start miner controller: {e}")
            return None
    
    def start_watchdog(self, miner_controller):
        """Start watchdog thread"""
        try:
            from modules.watchdog import MinerWatchdog
            watchdog = MinerWatchdog(miner_controller)
            
            def watchdog_loop():
                while self.running:
                    try:
                        watchdog.check()
                        time.sleep(60)  # Check every minute
                    except Exception as e:
                        logger.error(f"Watchdog error: {e}")
                        time.sleep(60)
            
            thread = threading.Thread(target=watchdog_loop, daemon=True, name="Watchdog")
            thread.start()
            self.threads.append(thread)
            logger.info("✅ Watchdog started")
            return watchdog
        except Exception as e:
            logger.error(f"Failed to start watchdog: {e}")
            return None

    def start_pool_manager(self):
        """Start pool manager thread"""
        try:
            from modules.pool_manager import PoolManager
            self.pool_manager = PoolManager()

            def pool_loop():
                while self.running:
                    try:
                        switched = self.pool_manager.check_failover()
                        if switched and self.miner:
                            self.miner._generate_config()
                            self.miner.restart()
                        time.sleep(MiningConfig.POOL_FAILOVER_CHECK_MINUTES * 60)
                    except Exception as e:
                        logger.error(f"Pool manager error: {e}")
                        time.sleep(60)

            thread = threading.Thread(target=pool_loop, daemon=True, name="PoolManager")
            thread.start()
            self.threads.append(thread)
            logger.info("✅ Pool manager started")
            return self.pool_manager
        except Exception as e:
            logger.error(f"Failed to start pool manager: {e}")
            return None
    
    def start_earnings_tracker(self):
        """Start earnings tracker thread"""
        try:
            from modules.earnings_tracker import EarningsTracker
            tracker = EarningsTracker()
            
            def tracker_loop():
                while self.running:
                    try:
                        tracker.update_earnings()
                        time.sleep(3600)  # Check every hour
                    except Exception as e:
                        logger.error(f"Earnings tracker error: {e}")
                        time.sleep(3600)
            
            thread = threading.Thread(target=tracker_loop, daemon=True, name="EarningsTracker")
            thread.start()
            self.threads.append(thread)
            logger.info("✅ Earnings tracker started")
            return tracker
        except Exception as e:
            logger.error(f"Failed to start earnings tracker: {e}")
            return None
    
    def start_withdrawal_manager(self):
        """Start withdrawal manager thread"""
        try:
            from modules.withdrawal import WithdrawalManager
            if not MiningConfig.WITHDRAWAL_ENABLED:
                logger.info("⏭️  Withdrawal manager disabled (set WITHDRAWAL_ENABLED=true to enable)")
                return None
            
            manager = WithdrawalManager()
            
            def withdrawal_loop():
                while self.running:
                    try:
                        manager.check_and_process()
                        time.sleep(86400)  # Check daily
                    except Exception as e:
                        logger.error(f"Withdrawal manager error: {e}")
                        time.sleep(86400)
            
            thread = threading.Thread(target=withdrawal_loop, daemon=True, name="WithdrawalManager")
            thread.start()
            self.threads.append(thread)
            logger.info("✅ Withdrawal manager started")
            return manager
        except Exception as e:
            logger.error(f"Failed to start withdrawal manager: {e}")
            return None
    
    def start_dashboard(self, miner_controller, monitor):
        """Start Flask dashboard"""
        try:
            from dashboard.app import create_app
            app = create_app(miner_controller, monitor)
            
            def dashboard_loop():
                try:
                    logger.info(f"🌐 Dashboard running at http://{MiningConfig.FLASK_HOST}:{MiningConfig.FLASK_PORT}")
                    app.run(
                        host=MiningConfig.FLASK_HOST,
                        port=MiningConfig.FLASK_PORT,
                        debug=False,
                        use_reloader=False
                    )
                except Exception as e:
                    logger.error(f"Dashboard error: {e}")
            
            thread = threading.Thread(target=dashboard_loop, daemon=True, name="Dashboard")
            thread.start()
            self.threads.append(thread)
            logger.info("✅ Flask dashboard started")
            return app
        except Exception as e:
            logger.error(f"Failed to start dashboard: {e}")
            return None
    
    def run(self):
        """Main run loop"""
        # Setup signal handlers
        self.setup_signal_handlers()
        
        # Start all components
        logger.info("\n📋 Starting components...\n")
        
        monitor = self.start_hardware_monitor()
        miner = self.start_miner_controller()
        
        if not miner:
            logger.critical("Failed to start miner, exiting")
            sys.exit(1)

        pool_manager = self.start_pool_manager()
        
        watchdog = self.start_watchdog(miner)
        tracker = self.start_earnings_tracker()
        withdrawal = self.start_withdrawal_manager()
        dashboard = self.start_dashboard(miner, monitor)
        
        logger.info("\n" + "="*70)
        logger.info("✅ MINING BOT FULLY OPERATIONAL")
        logger.info("="*70)
        logger.info(f"\n📊 Dashboard: http://localhost:{MiningConfig.FLASK_PORT}")
        logger.info(f"⛏️  Mining to: {MiningConfig.WORKER_NAME}")
        logger.info(f"💰 Monitor earnings at: supportxmr.com\n")
        
        # Keep the bot running
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            self.shutdown()
        except Exception as e:
            logger.error(f"Unexpected error in main loop: {e}", exc_info=True)
            self.shutdown()
    
    def shutdown(self):
        """Graceful shutdown"""
        logger.warning("\n🛑 Shutting down mining bot...")
        self.running = False

        # Stop miner first
        try:
            if self.miner:
                logger.info("Stopping miner...")
                self.miner.stop(force=False)
        except Exception as e:
            logger.error(f"Error stopping miner: {e}")

        # Wait for threads to finish (with timeout)
        logger.info("Waiting for threads to finish...")
        for thread in self.threads:
            if thread and thread.is_alive():
                thread.join(timeout=5)
        
        logger.info("✅ All components stopped")
        logger.info("="*70)
        logger.info("👋 Mining bot stopped. Goodbye!")
        logger.info("="*70)
        
        sys.exit(0)


def main():
    """Entry point"""
    try:
        bot = MiningBotOrchestrator()
        bot.run()
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        if logger:
            logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
