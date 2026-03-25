# 🪙 Mining Bot - README

**Monero (XMR) Mining Automation Bot with Web Dashboard**

> Automatic cryptocurrency mining, real-time monitoring, and earnings tracking. Optimized for CPU and GPU mining with built-in failover and auto-restart capabilities.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-green)
![License](https://img.shields.io/badge/license-MIT-black)
![Status](https://img.shields.io/badge/status-Production%20Ready-brightgreen)

---

## 📊 Quick Stats

- **Mining Algorithm:** RandomX (Monero/XMR)
- **Hardware Support:** CPU + GPU (NVIDIA/AMD)
- **Dashboard:** Real-time charts, live stats, system control
- **Uptime:** Auto-restart on failure, 6-hour periodic cycles
- **Pools:** SupportXMR (primary), XMRvsBeast (fallback)
- **Earnings:** Historical tracking, daily summaries, projections
- **Platforms:** Windows (Service/Docker), Linux (Docker/Standalone), macOS (Standalone)

---

## 🚀 Get Started in 5 Minutes

### Quickest Path

```bash
# 1. Automatic setup (does everything!)
python setup.py

# 2. Add wallet (30 seconds)
# Edit .env file, add your Monero wallet address

# 3. Start mining
python main.py

# 4. View dashboard
# Open: http://localhost:5000  ⛏️
```

**That's it! Mining is running.**

**[👉 Full Quick Start Guide →](QUICK_START_SUPER.md)**

---

## 🎯 What's Included

### 📦 Core Features

- ✅ **Automated Mining** - XMRig integration with auto-restart
- ✅ **Hardware Monitoring** - Real-time CPU/GPU metrics and temperatures
- ✅ **Pool Failover** - Automatic switch to backup pool on disconnection
- ✅ **Earnings Tracking** - SQLite database for historical analytics
- ✅ **Web Dashboard** - Real-time monitoring with Chart.js graphs
- ✅ **Auto-Restart** - Periodic restarts and crash recovery
- ✅ **Email Alerts** - Thermal and connectivity notifications (optional)
- ✅ **Configuration UI** - Web-based settings editor
- ✅ **Log Viewer** - Real-time log access from dashboard
- ✅ **Auto-Withdrawal** - Threshold-based earning withdrawals

### 🛠️ Deployment Options

1. **Standalone** - Development, manual launch
2. **Windows Service** - 24/7 background on Windows
3. **Docker** - Cloud-ready containerization

**[📘 Deployment Guide →](DEPLOYMENT.md)**

---

## 📂 Project Structure

```
mining_bot/
├── main.py                      # 🎯 Entry point, orchestration
├── config.py                    # ⚙️ Configuration management
├── logger_setup.py              # 📝 Logging configuration
│
├── modules/
│   ├── hardware_monitor.py      # 🖥️ CPU/GPU detection & metrics
│   ├── miner_controller.py      # ⛏️ XMRig process management
│   ├── pool_manager.py          # 🌐 Pool failover logic
│   ├── watchdog.py              # 👁️ Health monitoring & auto-restart
│   ├── earnings_tracker.py      # 💰 Financial tracking (SQLite)
│   ├── withdrawal.py            # 💸 Auto-withdrawal management
│   └── alerts.py                # 🚨 Alert system (email/SMS)
│
├── dashboard/
│   ├── app.py                   # 🌐 Flask routes (basic)
│   ├── app_advanced.py          # 🌐 Flask routes (advanced)
│   └── templates/
│       └── index.html           # 📊 Dashboard UI
│
├── xmrig/                       # ⛏️ Mining engine (auto-downloaded)
├── logs/                        # 📄 Log files (auto-rotating)
├── earnings.db                  # 💾 SQLite earnings history
│
├── setup.py                     # 🔧 Automatic setup script
├── win_service.py              # 🪟 Windows service wrapper
├── install_service.bat          # 🪟 Windows service installer
├── uninstall_service.bat        # 🪟 Windows service remover
├── run_mining_bot.bat           # ▶️ Quick launcher
│
├── Dockerfile                   # 🐳 Docker image definition
├── docker-compose.yml           # 🐳 Docker orchestration
├── requirements.txt             # 📦 Python dependencies
├── .env.example                 # ⚙️ Configuration template
│
└── docs/
    ├── README.md                # 📖 This file
    ├── QUICK_START_SUPER.md     # ⚡ 5-minute setup
    ├── DEPLOYMENT.md            # 🚀 Deployment guide
    ├── DOCKER.md                # 🐳 Docker detailed guide
    └── SOLUCION_ERRORES.md      # 🔧 Troubleshooting
```

---

## ⚙️ Configuration

### Essential Settings

```env
# Monero wallet address (REQUIRED)
WALLET_ADDRESS=your_wallet_here

# Mining pools
PRIMARY_POOL=pool.supportxmr.com:3333
SECONDARY_POOL=xmrvsbeast.com:3333

# CPU/GPU settings
CPU_THREADS=auto
USE_GPU=false

# Dashboard
FLASK_PORT=5000
```

### Advanced Settings

```env
# Mining
POOL_RECONNECT_INTERVAL=30
MINER_UPDATE_INTERVAL=5
AUTO_RESTART_HOURS=6

# Thermal management
MAX_CPU_TEMPERATURE=85
THERMAL_CHECK_INTERVAL=60

# Earnings tracking
WITHDRAWAL_THRESHOLD=0.01
WITHDRAWAL_ENABLED=false
MIN_WITHDRAWAL_AMOUNT=0.005

# Alerts
EMAIL_ENABLED=false
EMAIL_CONFIG=smtp.gmail.com:587:your_email@gmail.com:app_password
ALERT_ON_THERMAL=true
ALERT_ON_CONNECTIVITY=true
```

**[📖 Full Configuration Reference →](README.md#configuration)**

---

## 🖥️ Dashboard

Access at `http://localhost:5000`

### Real-Time Monitoring

- **Hash Rate** - Hashes per second with 60-point history
- **Shares** - Accepted/rejected work submissions
- **Temperatures** - CPU and GPU with thermal alerts
- **System Metrics** - RAM usage, CPU load
- **Earnings** - Daily total and lifetime accumulated
- **Pool Status** - Connection status and latency

### Control Panel

- ▶️ **Restart Miner** - Graceful XMRig restart
- ⏹️ **Stop Miner** - Pause mining temporarily
- ⚙️ **Settings** - Update configuration via web UI
- 📜 **Logs** - View recent log entries
- 💰 **Withdrawal** - Check earnings and withdrawal status

### API Endpoints

```bash
# Mining statistics
GET http://localhost:5000/api/miner/stats

# Hardware metrics
GET http://localhost:5000/api/hardware/metrics

# Earnings summary
GET http://localhost:5000/api/earnings/summary

# Pool statistics
GET http://localhost:5000/api/pool/stats

# System configuration
GET http://localhost:5000/api/config

# Health check
GET http://localhost:5000/health
```

---

## 📈 Expected Performance

### CPU Mining

| Core Count | Hash Rate | Daily Earnings |
|-----------|-----------|----------------|
| 2-core | 200-400 H/s | $0.10-0.50 |
| 4-core | 400-800 H/s | $0.25-1.00 |
| 8-core | 800-1600 H/s | $0.50-2.50 |
| 16+ core | 1600+ H/s | $2.00+ |

### GPU Mining

| GPU | Hash Rate | Daily Earnings |
|-----|-----------|----------------|
| GTX 1050 | 50 H/s | $0.30+ |
| RTX 2070 | 150 H/s | $0.90+ |
| RTX 3080 | 350+ H/s | $2.00+ |
| A100 (Data Center) | 800+ H/s | $5.00+ |

*Based on current Monero price (~$150) and electricity cost (~$0.10/kWh)*

---

## 🔧 Installation Methods

### Method 1: Automatic Setup (Recommended)

**One command does everything:**

```bash
python setup.py
```

Automatically:
- Downloads XMRig cross-platform
- Creates Python virtual environment
- Installs all dependencies
- Generates .env configuration
- Validates installation

**[👉 Setup Guide →](DEPLOYMENT.md#setup-automation)**

### Method 2: Manual Setup

```bash
# Create venv
python -m venv venv

# Activate
# Windows: venv\Scripts\activate
# Linux/macOS: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env
nano .env  # Edit with wallet address

# Start
python main.py
```

### Method 3: Windows Service

```bash
# Run as Administrator
.\install_service.bat

# Mining now runs in background 24/7!
```

**[👉 Windows Service Guide →](DEPLOYMENT.md#deployment-method-2-windows-service)**

### Method 4: Docker

```bash
# Start
docker-compose up -d

# Stop
docker-compose down
```

**[👉 Docker Guide →](DOCKER.md)**

---

## 🚀 Deployment Options

### Quick Comparison

| | Standalone | Windows Service | Docker |
|---|-----------|-----------------|--------|
| Setup | 2 min | 3 min | 3 min |
| 24/7 Mining | ❌ Terminal | ✅ Background | ✅ Container |
| Multi-Instance | ❌ No | ❌ No | ✅ Yes |
| Cloud Ready | ❌ No | ❌ No | ✅ Yes |
| Resource Use | High | Low | Low |
| Best For | Dev/Test | Windows Servers | Production |

**[👉 Deployment Guide →](DEPLOYMENT.md)**

---

## 📊 Monitoring & Management

### Dashboard

```bash
# Access web dashboard
http://localhost:5000
```

### Command Line

```bash
# View current stats
curl http://localhost:5000/api/stats | python -m json.tool

# Miner stats
curl http://localhost:5000/api/miner/stats | python -m json.tool

# Earnings summary
curl http://localhost:5000/api/earnings/summary | python -m json.tool

# Hardware metrics
curl http://localhost:5000/api/hardware/metrics | python -m json.tool
```

### Service Management

**Windows Service:**
```bash
# Start
net start MiningBot

# Stop
net stop MiningBot

# Check status
sc query MiningBot
```

**Docker:**
```bash
# View logs
docker-compose logs -f

# Restart
docker-compose restart

# Status
docker-compose ps
```

---

## 🔒 Security

### Best Practices

- ✅ Keep `.env` file secure (contains wallet address)
- ✅ Use pool-provided wallet addresses
- ✅ Don't expose dashboard to internet (use VPN)
- ✅ Regular backups of earnings.db
- ✅ Monitor wallet for unauthorized activity

### Wallet Address

- **Never share** private keys in configuration
- **Use only** pool-provided wallet addresses
- **Verify** wallet address before starting
- **Backup** withdrawal wallet address separately

### Network

- Dashboard accessible locally only: `http://localhost:5000`
- Use VPN for remote access
- Firewall allows outbound mining (port 3333)
- No inbound ports required

---

## 🐛 Troubleshooting

### Common Issues

**Mining shows 0 H/s?**
```bash
# Check pool connection
ping pool.supportxmr.com

# Verify wallet in .env
grep WALLET_ADDRESS .env

# Check logs
tail -f logs/mining_bot_latest.log

# Restart
Ctrl+C
python main.py
```

**Dashboard not loading?**
```bash
# Check Flask running
curl http://localhost:5000

# Check port in use
# Windows: netstat -ano | findstr :5000
# Linux: lsof -i :5000

# Try different port: FLASK_PORT=5001 in .env
```

**High CPU load but low hash rate?**
```bash
# Likely thermal throttling
# Reduce threads in .env: CPU_THREADS=4
# Improve cooling/ventilation
```

**Service won't start (Windows)?**
```bash
# Check event logs
eventvwr.msc

# Reinstall service
.\uninstall_service.bat
.\install_service.bat  # As Admin
```

**[👉 Full Troubleshooting Guide →](SOLUCION_ERRORES.md)**

---

## 📈 Earnings & Withdrawal

### Tracking Earnings

- **Real-time** updates in dashboard
- **Daily summaries** stored in SQLite
- **Historical graphs** show earnings trends
- **Projections** estimate hourly/daily totals

### Auto-Withdrawal

Configure in `.env`:

```env
WITHDRAWAL_ENABLED=true
WITHDRAWAL_THRESHOLD=0.01  # Withdraw at 0.01 XMR
WITHDRAWAL_ADDRESS=your_personal_wallet
```

When threshold reached:
1. ✅ Bot detects earnings ≥ threshold
2. ✅ Submits withdrawal to pool
3. ✅ Logs transaction in dashboard
4. ✅ Emails confirmation (if enabled)

---

## 🔄 Maintenance

### Regular Tasks

- **Daily** ✅ Check logs, verify hash rate
- **Weekly** ✅ Review earnings, check withdrawals
- **Monthly** ✅ Backup earnings.db, update XMRig
- **Quarterly** ✅ Performance optimization, security review

### Updates

```bash
# Update XMRig
python setup.py

# Update dependencies
pip install --upgrade -r requirements.txt

# Update Mining Bot
# Pull latest from git or redownload
```

### Backups

```bash
# Backup earnings
cp earnings.db earnings.db.$(date +%Y%m%d).backup

# Backup logs
tar -czf logs_backup.tar.gz logs/

# Backup configuration
cp .env .env.backup
```

---

## 📚 Documentation

- **[⚡ Super Quick Start (5 min)](QUICK_START_SUPER.md)** - Fast track to mining
- **[🚀 Deployment Guide](DEPLOYMENT.md)** - All deployment methods
- **[🐳 Docker Setup](DOCKER.md)** - Containerized deployment
- **[🔧 Troubleshooting](SOLUCION_ERRORES.md)** - Common issues & fixes

---

## 💡 Tips for Optimal Mining

### Hardware Optimization

1. **CPU Cores** - Use all available cores for maximum hash rate
2. **Temperature** - Keep CPU <80°C for best performance
3. **Power** - Lower voltage = less heat but needs tuning
4. **GPU** - Enable for 2-20x hash rate boost

### Power Efficiency

1. **Undervolting** - Reduce voltage to lower power consumption
2. **Frequency Scaling** - Lower frequency for efficiency
3. **Thread Count** - Balance hash rate vs temperature
4. **Thermal Management** - Better cooling = higher hash rate

### Profitability

1. **Electricity Cost** - Most important factor
2. **Hardware Quality** - Better hardware = more/stable mining
3. **Pool Choice** - Lower fees = better earnings
4. **Uptime** - 24/7 mining beats interrupted sessions

---

## ❓ FAQ

**Q: Is this legal?**
A: ✅ Yes, cryptocurrency mining is legal in most countries. Check local regulations.

**Q: Will it damage my hardware?**
A: ⚠️ Mining creates heat, but within safe limits. Thermal monitoring prevents damage. Proper cooling recommended.

**Q: How much electricity does it use?**
A: Depends on hardware. CPU: 50-150W, GPU: 100-400W. Calculate based on local rates.

**Q: Can I mine with multiple machines?**
A: ✅ Yes! Use same wallet address on each machine. Dashboard addresses aggregate or separate per machine.

**Q: How do I withdraw?**
A: Auto-withdrawal at threshold, or manual from pool dashboard.

**Q: Why Monero/XMR?**
A: ASIC-resistant, fair to CPU/GPU, privacy-focused, active community.

**Q: What if my PC crashes?**
A: Bot restarts automatically when daemon restarts. All earnings preserved in database.

---

## 🤝 Community & Support

- **Issues** - Report bugs in GitHub issues
- **Discussions** - Ask questions in discussions tab
- **Mining Communities**
  - [r/Monero](https://reddit.com/r/Monero)
  - [SupportXMR Discord](https://discord.gg/TuqVnvFV)
  - Monero Community Forums

---

## 📖 Resources

- **Monero** - https://www.monero.how/
- **XMRig** - https://xmrig.com/
- **SupportXMR Pool** - https://pool.supportxmr.com/
- **XMRvsBeast Pool** - https://xmrvsbeast.com/

---

## 📄 License

MIT License - See LICENSE file for details

Free to use, modify, and distribute.

---

## 🎯 Getting Started

**👉 [Quick Start in 5 Minutes](QUICK_START_SUPER.md)**

**👉 [Full Deployment Guide](DEPLOYMENT.md)**

---

**Start mining Monero now! ⛏️💰**

```bash
python setup.py          # Automatic setup
python main.py           # Start mining
# Open: http://localhost:5000
```

---

**Last Updated:** 2024
**Version:** 1.0.0
**Status:** Production Ready ✅
