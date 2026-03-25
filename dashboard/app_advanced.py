"""
Advanced Flask dashboard with configuration editor
"""

import logging
import os
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from datetime import datetime
import json
from pathlib import Path

logger = logging.getLogger('Dashboard')


def create_app(miner_controller, hardware_monitor):
    """
    Create Flask application
    
    Args:
        miner_controller: MinerController instance
        hardware_monitor: HardwareMonitor instance
    
    Returns:
        Flask app instance
    """
    app = Flask(__name__, template_folder='templates', static_folder='static')
    CORS(app)
    
    # Store references
    app.miner = miner_controller
    app.monitor = hardware_monitor
    
    # ===== MAIN DASHBOARD =====
    @app.route('/')
    def index():
        """Render main dashboard"""
        return render_template('index.html')
    
    @app.route('/settings')
    def settings():
        """Render settings page"""
        return render_template('settings.html')
    
    # ===== API ENDPOINTS =====
    
    @app.route('/api/stats')
    def api_stats():
        """Get current statistics"""
        try:
            miner_stats = app.miner.get_stats() if app.miner else {}
            hardware_metrics = app.monitor.get_metrics() if app.monitor else {}
            
            return jsonify({
                'timestamp': datetime.now().isoformat(),
                'miner': miner_stats,
                'hardware': hardware_metrics,
            })
        except Exception as e:
            logger.error(f"Error getting stats: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/miner/stats')
    def miner_stats():
        """Get miner-specific statistics"""
        try:
            stats = app.miner.get_stats() if app.miner else {}
            return jsonify(stats)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/hardware/metrics')
    def hardware_metrics():
        """Get hardware metrics"""
        try:
            metrics = app.monitor.get_metrics() if app.monitor else {}
            return jsonify(metrics)
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/config')
    def get_config():
        """Get bot configuration"""
        from config import MiningConfig
        return jsonify(MiningConfig.to_dict())
    
    @app.route('/api/config/update', methods=['POST'])
    def update_config():
        """Update bot configuration"""
        try:
            data = request.get_json()
            env_file = Path('.env')
            
            if not env_file.exists():
                return jsonify({'error': '.env file not found'}), 400
            
            # Read current .env
            content = env_file.read_text()
            
            # Update values
            for key, value in data.items():
                key_upper = key.upper()
                # Simple replacement (could be more robust)
                lines = content.split('\n')
                found = False
                for i, line in enumerate(lines):
                    if line.startswith(key_upper + '='):
                        lines[i] = f"{key_upper}={value}"
                        found = True
                        break
                
                if not found:
                    # Add if not found
                    lines.append(f"{key_upper}={value}")
                
                content = '\n'.join(lines)
            
            # Write back
            env_file.write_text(content)
            
            return jsonify({
                'success': True,
                'message': 'Configuration updated. Bot restart required.',
            })
        
        except Exception as e:
            logger.error(f"Error updating config: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/miner/control/<action>', methods=['POST'])
    def miner_control(action):
        """Control miner (start/stop/restart)"""
        try:
            if action == 'restart':
                result = app.miner.restart()
                return jsonify({'success': result, 'action': 'restart'})
            elif action == 'stop':
                result = app.miner.stop()
                return jsonify({'success': result, 'action': 'stop'})
            elif action == 'start':
                result = app.miner.start()
                return jsonify({'success': result, 'action': 'start'})
            else:
                return jsonify({'error': 'Unknown action'}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/earnings/summary')
    def earnings_summary():
        """Get earnings summary"""
        try:
            from earnings_tracker import EarningsTracker
            tracker = EarningsTracker()
            
            daily = tracker.get_daily_earnings(days=7)
            lifetime = tracker.get_lifetime_stats()
            
            return jsonify({
                'daily': daily,
                'lifetime': lifetime,
            })
        except Exception as e:
            logger.error(f"Error getting earnings: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/withdrawal/check')
    def check_withdrawal():
        """Check withdrawal status"""
        try:
            from withdrawal import WithdrawalManager
            manager = WithdrawalManager()
            
            return jsonify(manager.dry_run())
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/hardware/thermal-check')
    def thermal_check():
        """Check thermal status"""
        try:
            has_alert, message = app.monitor.check_thermal_alert() if app.monitor else (False, None)
            
            return jsonify({
                'has_alert': has_alert,
                'message': message,
                'should_throttle': app.monitor.should_throttle() if app.monitor else False,
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/pool/stats')
    def pool_stats():
        """Get pool statistics"""
        try:
            from pool_manager import PoolManager
            from config import MiningConfig
            
            manager = PoolManager()
            stats = manager.get_pool_stats()
            
            return jsonify(stats)
        except Exception as e:
            logger.error(f"Error getting pool stats: {e}")
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/logs/tail')
    def logs_tail():
        """Get last N lines of log"""
        try:
            lines = request.args.get('lines', 50, type=int)
            log_dir = Path('logs')
            
            if not log_dir.exists():
                return jsonify({'lines': []})
            
            # Get most recent log file
            log_files = list(log_dir.glob('*.log'))
            if not log_files:
                return jsonify({'lines': []})
            
            log_file = max(log_files, key=os.path.getmtime)
            
            # Read last N lines
            with open(log_file, 'r') as f:
                all_lines = f.readlines()
                tail_lines = all_lines[-lines:] if len(all_lines) > lines else all_lines
            
            return jsonify({
                'file': str(log_file),
                'lines': tail_lines,
                'total_lines': len(all_lines),
            })
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/health')
    def health():
        """Health check endpoint"""
        return jsonify({'status': 'ok', 'timestamp': datetime.now().isoformat()})
    
    return app
