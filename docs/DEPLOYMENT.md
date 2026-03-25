# 🚀 Mining Bot - Deployment Guide

Complete deployment strategies for Mining Bot. Choose your deployment model based on your needs.

## 🎯 Deployment Models Comparison

| Feature | Standalone | Windows Service | Docker |
|---------|-----------|-----------------|--------|
| Setup Time | 5 min | 10 min | 10 min |
| Auto-restart | Manual | ✅ Automatic | ✅ Automatic |
| 24/7 Mining | ❌ Terminal needed | ✅ Background | ✅ Background |
| Multi-instance | ❌ Single | ❌ Single | ✅ Multiple |
| Cloud Ready | ❌ No | ❌ Windows only | ✅ Yes |
| CPU Resources | High | Low | Low |
| Scalability | ❌ No | ❌ No | ✅ Yes |
| Best For | Dev/Testing | Windows servers | Cloud/Production |

## 📋 Pre-Deployment Checklist

- [ ] Python 3.10+ installed
- [ ] `.env` file created with `WALLET_ADDRESS`
- [ ] Wallet address verified on SupportXMR or pool of choice
- [ ] Firewall allows outbound connections (port 3333)
- [ ] At least 100MB free disk space
- [ ] At least 512MB free RAM
- [ ] Internet connection stable

## 🔧 Setup Automation

### Automatic Setup Script

First time setup is automated:

```bash
# Windows
python setup.py

# Linux/macOS
python3 setup.py
```

**What setup.py does:**
1. Creates project directories
2. Downloads XMRig 6.20.0 (cross-platform)
3. Creates Python virtual environment
4. Installs Python dependencies
5. Generates `.env` from template
6. Validates installation
7. Prints next steps

### Manual Setup (if needed)

```bash
# Create directories
mkdir -p {xmrig,logs}

# Create virtual environment
python -m venv venv

# Activate venv
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy env template
cp .env.example .env

# Edit .env with wallet address
nano .env  # or use your editor

# Verify installation
python test_setup.py
```

## 🖥️ Deployment Method 1: Standalone

Best for: Development, testing, single manual launch

### Quick Start

```bash
# 1. Run setup (once)
python setup.py

# 2. Activate environment
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

# 3. Start mining
python main.py

# 4. View dashboard
# Open: http://localhost:5000
```

### Manual Mining Stop

Press `Ctrl+C` in terminal

### Logs

```bash
# View current session
python main.py 2>&1 | tee logs/current.log

# View previous logs
tail -f logs/mining_bot_YYYY-MM-DD.log
```

## 🪟 Deployment Method 2: Windows Service (Windows Only)

Best for: Windows servers, 24/7 unattended mining

### ⚠️ Requirements
- Windows 7+ (Service support)
- Administrator access
- pywin32 package (auto-installed)

### Installation

```bash
# 1. Run setup (once)
python setup.py

# 2. Run installer as Administrator
# Right-click "install_service.bat" → Run as Administrator

# Or from PowerShell (as Admin):
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope CurrentUser
.\install_service.bat
```

**What install_service.bat does:**
1. Checks admin privileges
2. Installs pywin32 dependencies
3. Registers Mining Bot as Windows Service
4. Sets service to auto-start on boot
5. Prints management commands

### Managing Service

```bash
# Start service
net start MiningBot
# or from Services GUI: services.msc → Mining Bot → Start

# Stop service
net stop MiningBot

# Check status
sc query MiningBot

# View service logs
wevtlog.msc  # Event Viewer

# Auto-start on boot
sc config MiningBot start=auto
```

### Uninstall

```bash
# Method 1: Run as Administrator
.\uninstall_service.bat

# Method 2: Manual
# Open Services (services.msc)
# Right-click "Mining Bot" → Delete
```

### Verify Mining is Running

```bash
# Access dashboard
http://localhost:5000

# Check service
tasklist | find "python"

# View logs
type logs\mining_bot_latest.log
```

### Troubleshooting

```bash
# Service won't start?
sc query MiningBot  # Check status

# Check event logs
eventvwr.msc

# Reinstall
.\uninstall_service.bat
.\install_service.bat

# Manual run to see errors
python main.py
```

## 🐳 Deployment Method 3: Docker (All Platforms)

Best for: Cloud, scalability, consistency, production

### Prerequisites

- Docker installed ([docker.io](https://docker.io))
- docker-compose (included with Docker Desktop)

### Installation

```bash
# 1. Create .env
cp .env.example .env
# Edit .env with WALLET_ADDRESS

# 2. Build and start
docker-compose up -d

# 3. View dashboard
http://localhost:5000
```

### Restart Container

```bash
# Soft restart (graceful)
docker-compose restart

# Hard restart (force)
docker-compose restart --force

# Full rebuild
docker-compose down
docker build --no-cache -t mining-bot:latest .
docker-compose up -d
```

### View Logs

```bash
# Real-time logs
docker-compose logs -f

# Last 100 lines
docker-compose logs --tail=100

# Save logs to file
docker-compose logs > logs.txt
```

### Container Management

```bash
# Check container status
docker-compose ps

# Execute command in container
docker-compose exec mining-bot /bin/bash

# View container stats
docker stats mining-bot

# Remove container (keep volumes)
docker-compose down

# Remove everything (clean slate)
docker-compose down -v
```

### GPU Support (NVIDIA)

```bash
# 1. Install nvidia-docker (Linux)
# Follow: https://github.com/NVIDIA/nvidia-docker

# 2. Uncomment GPU lines in docker-compose.yml

# 3. Set in .env
USE_GPU=true
GPU_DEVICES=0

# 4. Start
docker-compose up -d
```

See [DOCKER.md](DOCKER.md) for detailed Docker instructions.

## 📊 Dashboard Access

After deployment, access dashboard at:

```
http://localhost:5000
```

### Features

- Real-time hash rate graph
- CPU/GPU temperature monitoring
- Accepted/rejected shares
- Earnings summary (daily/lifetime)
- System metrics (RAM, CPU usage)
- Miner control buttons (restart/stop)
- Configuration editor (advanced)
- Pool statistics
- Log viewer

## 📈 Monitoring

### Check Mining Status

```bash
# View hash rate
curl http://localhost:5000/api/miner/stats

# View earnings
curl http://localhost:5000/api/earnings/summary

# View hardware metrics
curl http://localhost:5000/api/hardware/metrics

# View pool stats
curl http://localhost:5000/api/pool/stats
```

### System Health

```bash
# Health check
curl http://localhost:5000/health

# All stats
curl http://localhost:5000/api/stats | python -m json.tool
```

### Monitor While Mining

```bash
# Real-time dashboard (best)
http://localhost:5000

# Terminal monitoring
# Windows
Get-Process python | Select-Object CPU, Memory, ProcessName

# Linux
watch "ps aux | grep mining"
```

## 🔄 Configuration Changes

### Update Mining Settings

**Method 1: Web UI (Easiest)**
1. Open `http://localhost:5000`
2. Click "Settings" tab
3. Edit configuration
4. Click "Save & Restart"

**Method 2: Edit .env File**
```bash
nano .env
# Change WALLET_ADDRESS, pool URLs, etc.

# Restart bot
# Standalone: Ctrl+C, then python main.py
# Windows Service: net stop MiningBot && net start MiningBot
# Docker: docker-compose restart
```

**Common Changes:**
```env
# Change wallet
WALLET_ADDRESS=your_new_wallet_address

# Change pool
PRIMARY_POOL=xmrvsbeast.com:3333

# Change CPU threads
CPU_THREADS=4

# Enable/disable GPU
USE_GPU=true
```

## 🛡️ Security Considerations

### Firewall

```bash
# Allow incoming (dashboard)
sudo ufw allow 5000/tcp

# Allow outgoing (mining)
sudo ufw allow out 3333/tcp
```

### Network Isolation

- Don't expose dashboard to internet
- Use VPN for remote access
- Change Flask port if exposing
- Use HTTPS reverse proxy (nginx)

### Wallet Security

- **Never share private keys** in config
- Use pool-provided wallet addresses only
- Verify wallet address before starting
- Keep withdrawal address in secure location

## 🚨 Troubleshooting

### Bot Won't Start

```bash
# 1. Check Python version
python --version  # Must be 3.10+

# 2. Check .env file
cat .env  # Verify WALLET_ADDRESS is set

# 3. Check dependencies
pip list | grep -E "(flask|psutil)"

# 4. Run in verbose mode
python main.py --debug
```

### Low Hash Rate

```bash
# 1. Check XMRig running
ps aux | grep xmrig

# 2. Check pool connection
python -c "from modules.pool_manager import PoolManager; pm = PoolManager(); print(pm.is_pool_reachable())"

# 3. Check CPU threads
cat .env | grep CPU_THREADS

# 4. Increase threads in .env
```

### Pool Connection Issues

```bash
# 1. Check internet
ping pool.supportxmr.com

# 2. Check firewall
sudo iptables -L -n | grep 3333

# 3. Try different pool
# Set SECONDARY_POOL in .env

# 4. Check pool status
curl https://pool.supportxmr.com/api/pool/stats
```

### High CPU Usage During Setup

Normal! XMRig downloads and verifies binary. Wait 30 seconds. If persistent, check logs.

### Dashboard Not Loading

```bash
# 1. Check Flask running
curl http://localhost:5000

# 2. Check port
netstat -an | grep 5000  # Windows: netstat -ano | findstr :5000

# 3. Check logs
tail -f logs/mining_bot_latest.log | grep Flask

# 4. Restart bot
```

## 📊 Performance Tuning

### CPU Mining Optimization

```env
# Use all cores
CPU_THREADS=auto

# Or specific count
CPU_THREADS=8

# Reduce power (lower hash rate but lower voltage)
CPU_POWER=medium
```

### Memory Management

```env
# Max memory for pool connection
POOL_MAX_MEMORY=512

# Database cache
CACHE_SIZE=100000
```

### I/O Optimization

```env
# Log rotation (reduce disk I/O)
LOG_MAX_SIZE=10485760  # 10MB

# Database optimization
DB_WAL_MODE=true
```

## 📅 Maintenance

### Regular Tasks

- **Daily**: Check logs for errors, verify hash rate
- **Weekly**: Verify earnings, check pool payouts
- **Monthly**: Backup earnings.db, update XMRig
- **Quarterly**: Review performance metrics, optimize settings

### Update XMRig

```bash
# Stop mining
# Method depends on deployment

# Re-run setup
python setup.py  # Downloads latest XMRig

# Restart
```

### Backup Data

```bash
# Backup earnings database
cp earnings.db earnings.db.backup

# Backup logs
tar -czf logs_backup.tar.gz logs/

# Backup configuration
cp .env .env.backup
```

## 🎓 Next Steps

1. ✅ Complete setup using `python setup.py`
2. ✅ Choose deployment method (Standalone/Service/Docker)
3. ✅ Start mining and verify in dashboard
4. ✅ Monitor earnings and performance
5. ✅ Configure alerts and withdrawal settings
6. ✅ Optimize for your hardware

## 📖 Additional Resources

- [Quick Start Guide](QUICK_START.md) - 5-minute setup
- [Docker Setup](DOCKER.md) - Detailed Docker instructions
- [Configuration Guide](README.md) - All settings reference
- [Troubleshooting](SOLUCION_ERRORES.md) - Common issues

---

**Choose your deployment method and start mining! ⛏️**
