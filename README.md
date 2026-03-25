# ⛏️ Monero Mining Bot

Professional cryptocurrency mining automation bot for Monero (XMR) using XMRig as the backend miner.

## 🚀 Features

✅ **Automatic Mining** - Set it and forget it, mines 24/7  
✅ **Hardware Monitoring** - Real-time CPU/GPU temperature and usage tracking  
✅ **Auto-Restart** - Watchdog service automatically restarts if miner crashes  
✅ **Pool Failover** - Automatic switch to secondary pool if primary fails  
✅ **Earnings Tracking** - Track earnings via pool API and SQLite database  
✅ **Web Dashboard** - Beautiful real-time monitoring dashboard  
✅ **Thermal Protection** - Automatic throttling if temperatures get too high  
✅ **Email Alerts** - Optional alerts for temperature, connectivity, and crashes  
✅ **Auto-Withdrawal** - Automatic withdrawal of earnings (configurable)

## 📋 Requirements

- **Python 3.10+**
- **XMRig** (mining software) - [Download](https://github.com/xmrig/xmrig/releases)
- **Monero Wallet** - [Create here](https://www.monero.how/how-to-buy-monero)
- **Pool Account** - [SupportXMR](https://supportxmr.com) or [XMRvsBeast](https://xmrvsbeast.com)

## 📁 Project Structure

```
mining_bot/
├── main.py                    # Entry point
├── config.py                  # Configuration management
├── logger_setup.py            # Logging setup
├── hardware_monitor.py        # CPU/GPU monitoring
├── miner_controller.py        # XMRig process manager
├── pool_manager.py            # Pool management & failover
├── watchdog.py                # Auto-restart service
├── earnings_tracker.py        # Earnings tracking
├── withdrawal.py              # Auto-withdrawal
├── alerts.py                  # Alert system
├── dashboard/
│   ├── app.py                 # Flask web app
│   └── templates/
│       └── index.html         # Dashboard UI
├── logs/                      # Log files
├── requirements.txt           # Python dependencies
├── .env.example               # Configuration template
└── README.md                  # This file
```

## 🔧 Installation

### 1. Clone/Download Project

```bash
git clone https://github.com/yourusername/mining_bot.git
cd mining_bot
```

### 2. Install Python Dependencies

```bash
# Windows
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Download XMRig

**Windows:**
```bash
# Download from: https://github.com/xmrig/xmrig/releases
# Extract to: ./xmrig/xmrig.exe
mkdir xmrig
# Extract downloaded .zip file into this folder
```

**Linux:**
```bash
# Download pre-built binary or compile from source
wget https://github.com/xmrig/xmrig/releases/download/v6.20.0/xmrig-6.20.0-linux-x64.tar.gz
tar -xzf xmrig-6.20.0-linux-x64.tar.gz
mv xmrig-6.20.0 xmrig
```

### 4. Configure Environment

```bash
# Copy example config
cp .env.example .env

# Edit .env with your settings
# Windows
notepad .env

# Linux/Mac
nano .env
```

**Key settings to configure:**
```env
# Your Monero wallet address
WALLET_ADDRESS=your_wallet_here

# Mining pool
PRIMARY_POOL=pool.supportxmr.com:3333
SECONDARY_POOL=xmrvsbeast.com:3333

# Enable CPU mining
USE_CPU=true

# Enable GPU mining (if you have one)
USE_GPU=false
```

### 5. Verify Monero Wallet

Go to [SupportXMR Dashboard](https://supportxmr.com/dashboard) and verify your wallet is valid before starting.

## ▶️ Running the Bot

### Basic Start

```bash
# Activate virtual environment first
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# Run the bot
python main.py
```

### With Logging

```bash
# The bot logs everything to logs/ directory
# View logs in real-time:
tail -f logs/miningbot.log
```

### Access Dashboard

Once running, open your browser and go to:
```
http://localhost:5000
```

You'll see:
- Real-time hash rate
- CPU/GPU temperatures
- Mining statistics
- Historical charts
- Miner controls

## ⚙️ Configuration Guide

### CPU Mining

To enable CPU mining (recommended for testing):

```env
USE_CPU=true
```

The bot will automatically use all CPU cores.

### GPU Mining

To enable GPU mining (NVIDIA):

```env
USE_GPU=true
GPU_DEVICES=0  # GPU index (0 for first GPU)
```

**GPU Requirements:**
- NVIDIA: CUDA drivers installed
- AMD: ROCm drivers installed

### Thermal Protection

Configure temperature limits:

```env
MAX_CPU_TEMP=80          # Critical limit
MAX_GPU_TEMP=83          # Critical limit
THERMAL_THROTTLE_TEMP=75 # Warning - reduces mining
```

### Auto-Restart

Restart miner periodically to prevent memory leaks:

```env
WATCHDOG_RESTART_HOURS=6  # Restart every 6 hours
```

### Pool Failover

Secondary pool takes over if primary fails:

```env
PRIMARY_POOL=pool.supportxmr.com:3333
SECONDARY_POOL=xmrvsbeast.com:3333
POOL_FAILOVER_CHECK_MINUTES=5  # Check every 5 min
```

### Email Alerts

Enable email notifications (optional):

```env
# Gmail example (generate app password first)
ALERT_EMAIL=smtp.gmail.com:587:your_email@gmail.com:your_app_password
```

### Auto-Withdrawal

Enable automatic daily withdrawal:

```env
WITHDRAWAL_ENABLED=true
WITHDRAWAL_THRESHOLD_XMR=0.01  # Withdraw when balance reaches 0.01 XMR
```

## 📊 Dashboard

Access the web dashboard at `http://localhost:5000`

**Displays:**
- Current hash rate in H/s
- Accepted/rejected shares
- CPU/GPU temperature and usage
- System RAM usage
- Historical charts (60-minute history)
- Miner controls (restart/stop)

## 📈 Expected Earnings

**CPU Mining (Ryzen 5):**
- Hash Rate: ~100 H/s
- Daily: ~0.05 XMR (~$15)
- Monthly: ~1.5 XMR (~$450)

**GPU Mining (RTX 3060):**
- Hash Rate: ~500 KH/s
- Daily: ~0.25 XMR (~$75)
- Monthly: ~7.5 XMR (~$2,250)

*Earnings depend on network difficulty and XMR price*

## 🔍 Monitoring

### View Logs

```bash
# All logs
tail -f logs/miningbot.log

# Specific module
grep "HardwareMonitor" logs/miningbot.log
grep "Watchdog" logs/miningbot.log
```

### Check Earnings

Visit your pool dashboard:
- [SupportXMR](https://supportxmr.com/dashboard)
- [XMRvsBeast](https://xmrvsbeast.com/dashboard)

### View Database

```bash
# Query SQLite database
sqlite3 earnings.db

# Get lifetime stats
SELECT COUNT(*), AVG(hashrate_hs) FROM earnings;

# Get daily summary
SELECT DATE(timestamp), SUM(balance_xmr) FROM earnings GROUP BY DATE(timestamp);
```

## 🐛 Troubleshooting

### Miner Won't Start

```bash
# Check if XMRig exists
ls -la xmrig/

# Verify XMRig is executable (Linux/Mac)
chmod +x xmrig/xmrig

# Test XMRig manually
./xmrig/xmrig --help
```

### Hash Rate is 0

```bash
# Check pool connectivity
ping pool.supportxmr.com

# Verify wallet address in .env
# Check firewall blocking port 3333
```

### Temperature alerts

```bash
# Lower your CPU speed or GPU clock
# Enable THERMAL_THROTTLE_TEMP in config
# Improve case ventilation
```

### Dashboard not accessible

```bash
# Check port 5000 is not in use
# Windows: netstat -na | findstr 5000
# Linux: lsof -i :5000

# Try different port in .env
FLASK_PORT=8080
```

## 🛡️ Security Notes

- **Never share your wallet address publicly** (well, it's technically public anyway in blockchain)
- **Don't mine on unsecured networks**
- **Use firewall to restrict dashboard access** if running on public IP
- **Keep XMRig and dependencies updated**

## 📝 License

MIT License - Feel free to use and modify

## 🤝 Contributing

Found a bug? Have a feature request?

1. Open an issue
2. Fork and create a branch
3. Submit a pull request

## 📞 Support

For help:
- Check the logs: `logs/miningbot.log`
- Review configuration: `.env`
- Test pool connectivity manually
- Check [GitHub Issues](https://github.com/yourusername/mining_bot/issues)

## 🎯 Roadmap

- [ ] Multi-pool automatic profitability switching
- [ ] Web-based configuration editor
- [ ] Telegram bot alerts
- [ ] Historical earnings export to CSV
- [ ] Docker containerization
- [ ] Windows service wrapper
- [ ] GPU temperature per card
- [ ] Mining pool statistics comparison

## 📊 Performance Tips

1. **CPU Mining:**
   - Disable Intel/AMD power saving: `powercfg /setactive SCHEME_MIN`
   - Disable screen sleep to maximize cooling
   - Run overnight for best results

2. **GPU Mining:**
   - Ensure good case ventilation
   - Clean GPU heatsink regularly
   - Use high-quality power supply (80+ Gold recommended)

3. **Network:**
   - Use wired Ethernet if possible
   - Keep ping to pool below 200ms
   - Primary and secondary pools on different ISPs for best failover

---

**Happy Mining! ⛏️**

Last Updated: March 2026
