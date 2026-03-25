"""
Flask dashboard application
Provides web interface for mining bot monitoring
"""

import logging
from flask import Flask, render_template, jsonify, Response
from flask_cors import CORS
from datetime import datetime
import json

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
    
    @app.route('/')
    def index():
        """Render main dashboard"""
        return render_template('index.html')
    
    @app.route('/debug/miner')
    def debug_miner():
        """Debug miner stats - raw Python output"""
        try:
            stats = app.miner.get_stats() if app.miner else {}
            return Response(f"Type: {type(app.miner).__name__}\n\nRAW get_stats():\n{stats}\n\nSTR:\n{str(stats)}", mimetype='text/plain')
        except Exception as e:
            return Response(f"Error: {e}", mimetype='text/plain', status=500)
    
    @app.route('/test/hashrate')
    def test_hashrate():
        """Test endpoint - return raw hashrate"""
        return jsonify({
            'current_hashrate_attr': getattr(app.miner, 'current_hashrate', 'NOTFOUND'),
            'get_stats_hashrate_hs': app.miner.get_stats()['hashrate_hs'] if app.miner else 'NO_MINER'
        })
    
    @app.route('/api/stats')
    def api_stats():
        """Get current statistics"""
        try:
            # Direct check of current_hashrate attribute
            direct_hashrate = app.miner.current_hashrate if hasattr(app.miner, 'current_hashrate') else "NO ATTR"
            logger.warning(f"🔎 DIRECT HASHRATE: {direct_hashrate}")
            
            miner_stats = app.miner.get_stats() if app.miner else {}
            logger.warning(f"🔎 GET_STATS RESULT: {miner_stats}")
            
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
            else:
                return jsonify({'error': 'Unknown action'}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/health')
    def health():
        """Health check endpoint"""
        return jsonify({'status': 'ok', 'timestamp': datetime.now().isoformat()})
    
    return app
