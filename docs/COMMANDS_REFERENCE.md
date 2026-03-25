# ⚡ Mining Bot - Command Reference

Quick reference guide for all important commands.

---

## 🚀 Setup Commands

### First-Time Setup (Automatic - Recommended)

```bash
# Setup everything automatically
python setup.py

# What it does:
# ✓ Downloads XMRig (Windows/Linux/macOS)
# ✓ Creates Python virtual environment
# ✓ Installs dependencies
# ✓ Generates .env configuration
# ✓ Validates installation
```

### Manual Setup

```bash
# Create virtual environment
python -m venv venv

# Activate (choose one)
venv\Scripts\activate              # Windows
source venv/bin/activate           # Linux/macOS

# Install dependencies
pip install -r requirements.txt

# Copy configuration template
cp .env.example .env

# Edit wallet address
nano .env                          # Linux/macOS
notepad .env                       # Windows
```

---

## ⛏️ Mining Operations

### Start Mining (Standalone)

```bash
# Activate virtual environment first
# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate

# Start mining
python main.py

# Expected output:
# [INFO] Mining Bot Starting...
# [INFO] Loading configuration...
# [INFO] Dashboard running on http://localhost:5000
```

### Stop Mining

```bash
# Press Ctrl+C in terminal

# Or from dashboard: click "Stop" button
```

### Restart Mining

```bash
# From terminal (while running):
# Ctrl+C to stop, then python main.py

# Or from dashboard: click "Restart" button
```

### View Dashboard

```bash
# Open in browser
http://localhost:5000

# Or from command line
curl http://localhost:5000
```

---

## 🪟 Windows Service Commands

### Install Service (Windows Only)

```bash
# Run as Administrator
.\install_service.bat

# Or from PowerShell (as Admin)
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope CurrentUser
.\install_service.bat
```

### Manage Service

```bash
# Start service
net start MiningBot

# Stop service
net stop MiningBot

# Check status
sc query MiningBot

# Uninstall service
.\uninstall_service.bat

# Or manually:
sc delete MiningBot
```

### Service Commands (PowerShell as Admin)

```powershell
# Get service status
Get-Service MiningBot

# Start
Start-Service -Name MiningBot

# Stop
Stop-Service -Name MiningBot

# Restart
Restart-Service -Name MiningBot

# Check logs
Get-EventLog -LogName Application -Source MiningBot -Newest 10
```

---

## 🐳 Docker Commands

### Build and Run

```bash
# Build image
docker build -t mining-bot:latest .

# Run container
docker run -d \
  --name mining-bot \
  -p 5000:5000 \
  -v $(pwd)/logs:/app/logs \
  -v $(pwd)/earnings.db:/app/earnings.db \
  -v $(pwd)/.env:/app/.env:ro \
  mining-bot:latest

# View logs
docker logs -f mining-bot

# Stop container
docker stop mining-bot

# Remove container
docker rm mining-bot
```

### Using Docker Compose (Recommended)

```bash
# Start mining bot
docker-compose up -d

# View logs
docker-compose logs -f

# View status
docker-compose ps

# Restart
docker-compose restart

# Stop and remove
docker-compose down

# Stop and remove volumes too (careful!)
docker-compose down -v
```

### Container Management

```bash
# Execute command in running container
docker exec mining-bot /bin/bash

# Check container stats
docker stats mining-bot

# View container processes
docker top mining-bot

# Copy file from container
docker cp mining-bot:/app/earnings.db ./earnings.db

# Copy file to container
docker cp ./config.json mining-bot:/app/config.json
```

---

## 📊 Monitoring Commands

### Dashboard API Endpoints

```bash
# All statistics
curl http://localhost:5000/api/stats | python -m json.tool

# Miner statistics
curl http://localhost:5000/api/miner/stats | python -m json.tool

# Hardware metrics
curl http://localhost:5000/api/hardware/metrics | python -m json.tool

# Earnings summary
curl http://localhost:5000/api/earnings/summary | python -m json.tool

# Pool statistics
curl http://localhost:5000/api/pool/stats | python -m json.tool

# Configuration
curl http://localhost:5000/api/config | python -m json.tool

# Health check
curl http://localhost:5000/health
```

### Log Viewing

```bash
# View current session
python main.py 2>&1 | tee logs/current.log

# View latest log file
tail -f logs/mining_bot_latest.log

# View last 50 lines
tail -50 logs/mining_bot_latest.log

# View specific date
ls logs/mining_bot_2024-*.log

# Search logs for error
grep ERROR logs/mining_bot_latest.log

# Count shares accepted
grep accepted logs/mining_bot_latest.log | wc -l
```

### System Monitoring

```bash
# View running processes
ps aux | grep mining          # Linux/macOS
tasklist | find "python"      # Windows

# Monitor resources (Linux)
top -p $(pgrep -f mining_bot)

# Monitor resources (macOS)
top -pid $(pgrep -f mining_bot)

# Monitor resources (Windows PowerShell)
Get-Process python | Select-Object Name, CPU, Memory

# Check port usage (Linux)
lsof -i :5000
netstat -tlnp | grep 5000

# Check port usage (Windows)
netstat -ano | findstr :5000
```

---

## ⚙️ Configuration Commands

### Edit Configuration

```bash
# Edit .env file
nano .env                      # Linux/macOS
notepad .env                   # Windows

# Or use editor of choice
vim .env                       # Linux/macOS
code .env                      # VS Code (all platforms)
```

### Key Configuration Changes

```bash
# Change wallet address
WALLET_ADDRESS=your_new_wallet

# Change primary pool
PRIMARY_POOL=xmrvsbeast.com:3333

# Change CPU threads
CPU_THREADS=8

# Enable GPU
USE_GPU=true

# Change dashboard port
FLASK_PORT=5001

# Change withdrawal threshold
WITHDRAWAL_THRESHOLD=0.05
```

### Verify Configuration

```bash
# View current configuration
cat .env | grep -v "^#"

# Check specific setting
grep WALLET_ADDRESS .env

# Test configuration
python -c "from config import MiningConfig; c = MiningConfig(); print(c)"

# Validate setup
python test_setup.py
```

---

## 📈 Performance Tuning

### CPU Settings

```bash
# Use all cores
CPU_THREADS=auto

# Specific core count
CPU_THREADS=8

# Disable CPU
CPU_THREADS=0
```

### Monitor Performance

```bash
# View current hash rate
curl http://localhost:5000/api/miner/stats | grep hash_rate

# View temperatures
curl http://localhost:5000/api/hardware/metrics | grep temp

# View system load
top                            # Linux
Activity Monitor               # macOS
Task Manager                   # Windows
```

### Adjustments

```bash
# Reduce CPU load (lower temp)
CPU_THREADS=4

# Increase hash rate (higher temp)
CPU_THREADS=auto

# Monitor then restart
python main.py
```

---

## 🔧 Troubleshooting Commands

### Check Health

```bash
# Health endpoint
curl http://localhost:5000/health

# Check process running
ps aux | grep main.py          # Linux/macOS
tasklist | find "python"       # Windows

# Check port listening
lsof -i :5000                  # Linux/macOS
netstat -ano | findstr :5000   # Windows
```

### Debug Issues

```bash
# Run with debug output
python main.py --debug

# Test all imports
python -c "import main; print('OK')"

# Test pool connection
python -c "from modules.pool_manager import PoolManager; pm = PoolManager(); print(pm.is_pool_reachable())"

# Test hardware detection
python -c "from modules.hardware_monitor import HardwareMonitor; hm = HardwareMonitor(); print(hm.get_metrics())"

# Test earnings database
python -c "from modules.earnings_tracker import EarningsTracker; et = EarningsTracker(); print(et.get_lifetime_stats())"
```

### Clear Issues

```bash
# Remove old logs
rm -rf logs/*                  # Linux/macOS
rmdir /s logs                  # Windows

# Reset database
rm earnings.db

# Reset configuration
rm .env
cp .env.example .env

# Reinstall dependencies
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

---

## 💾 Backup & Restore

### Backup

```bash
# Backup earnings database
cp earnings.db earnings.db.backup

# Backup configuration
cp .env .env.backup

# Backup logs
tar -czf logs_backup_$(date +%Y%m%d).tar.gz logs/

# Backup everything
tar -czf mining_bot_backup_$(date +%Y%m%d).tar.gz \
  earnings.db .env logs/ config.json xmrig/
```

### Restore

```bash
# Restore database
cp earnings.db.backup earnings.db

# Restore configuration
cp .env.backup .env

# Restore logs
tar -xzf logs_backup.tar.gz
```

---

## 🔐 Security Commands

### Secure Configuration

```bash
# Make .env read-only
chmod 600 .env                 # Linux/macOS
icacls .env /grant:r %username%:F /inheritance:e /t  # Windows

# Backup wallet securely
gpg --symmetric earnings.db && rm earnings.db
```

### Verify Security

```bash
# Check .env permissions
ls -l .env                     # Linux/macOS
icacls .env                    # Windows

# Check running processes
ps aux | grep python

# Check open ports
netstat -tlnp                  # Linux
netstat -ano -p tcp            # Windows
```

---

## 📦 Dependency Management

### Manage Python Packages

```bash
# List installed packages
pip list

# Show specific package
pip show flask

# Upgrade package
pip install --upgrade flask

# Install specific version
pip install flask==2.2.0

# Export requirements
pip freeze > requirements.txt

# Check for outdated packages
pip list --outdated
```

---

## 🎯 Daily Operations Checklist

### Daily (5 min)

```bash
# Check hash rate
curl http://localhost:5000/api/miner/stats | grep hash_rate

# View earnings
curl http://localhost:5000/api/earnings/summary

# Check temperature
curl http://localhost:5000/api/hardware/metrics | grep temp

# View logs for errors
tail -20 logs/mining_bot_latest.log | grep ERROR
```

### Weekly (15 min)

```bash
# Backup database
cp earnings.db earnings.db.$(date +%Y%m%d).backup

# Check pool statistics
curl http://localhost:5000/api/pool/stats

# Review daily earnings
curl http://localhost:5000/api/earnings/summary | python -m json.tool

# Update if needed
python setup.py
```

### Monthly (30 min)

```bash
# Backup everything
tar -czf mining_bot_monthly_$(date +%Y%m%d).tar.gz \
  earnings.db .env logs/ xmrig/

# Clean old logs
find logs/ -mtime +30 -delete

# Check updates
pip list --outdated

# Performance review
curl http://localhost:5000/api/stats | python -m json.tool > stats_$(date +%Y%m%d).json
```

---

## 🚀 Quick Command Map

| Need | Command |
|------|---------|
| First setup | `python setup.py` |
| Start mining | `python main.py` |
| Dashboard | `http://localhost:5000` |
| Stop mining | `Ctrl+C` |
| Windows service install | `.\install_service.bat` |
| Docker start | `docker-compose up -d` |
| View stats | `curl http://localhost:5000/api/stats` |
| View logs | `tail -f logs/mining_bot_latest.log` |
| View earnings | `curl http://localhost:5000/api/earnings/summary` |
| Health check | `curl http://localhost:5000/health` |
| Edit config | `nano .env` |
| Restart service | `net restart MiningBot` |
| Docker logs | `docker-compose logs -f` |
| Stop service | `net stop MiningBot` |
| Container stats | `docker stats mining-bot` |

---

## 📞 Get Help

```bash
# Test your setup
python test_setup.py

# Show logs for debugging
tail -50 logs/mining_bot_latest.log

# Check system info
python -c "import platform; print(platform.platform())"

# Test imports
python -c "import main; import config; print('All imports OK')"
```

---

**Bookmark this page for quick reference! 🔖**

*Last updated: 2024 | Mining Bot v1.0.0*
