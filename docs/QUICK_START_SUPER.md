# ⚡ Mining Bot - Super Quick Start (5 Minutes)

Get Mining Bot running in 5 minutes with automatic setup.

## 🎯 Prerequisites (2 minutes)

### Essential
1. **Python 3.10+** - [Download](https://www.python.org/downloads/)
   ```bash
   python --version
   ```

2. **Monero Wallet Address** - Get one:
   - Option A: [Create local wallet](https://www.monero.how/how-to-create-a-monero-wallet)
   - Option B: Use pool account (recommended for beginners)
     - Sign up at [pool.supportxmr.com](https://pool.supportxmr.com)
     - Your wallet = your pool username

### Recommended
- Windows 10+ / Ubuntu 20+ / macOS 10.15+
- Internet connection (5 Mbps minimum)
- 1GB free disk space
- 512MB free RAM

## ✨ Full Setup (3 minutes)

### Step 1: Get the Bot

```bash
# Navigate to mining_bot folder
cd mining_bot

# Run automatic setup
python setup.py
```

**What happens:**
- Downloads XMRig (mining engine) ✅
- Creates Python environment ✅
- Installs libraries ✅
- Creates .env config file ✅
- Validates everything ✅

**Output should show:**
```
✓ XMRig downloaded successfully
✓ Virtual environment created
✓ Dependencies installed
✓ .env configuration generated
✓ Installation validated!

Next steps:
1. Edit .env and add your wallet address
2. Run: python main.py
3. Open: http://localhost:5000
```

### Step 2: Add Your Wallet (30 seconds)

Edit `.env` file:

```bash
# Windows
notepad .env

# Linux/macOS
nano .env
```

Find and change this line:

```env
# Change this:
WALLET_ADDRESS=your_wallet_address_here

# To this (example):
WALLET_ADDRESS=42KTJhSZb9jVz9v7hzxFB2yGVR71Rw79vfD8w6gFrZSCx6emHAidH7w1xXWPRp2
```

**Need a wallet?**
- Quick way: Use pool username as wallet
- Secure way: [Create Monero wallet](https://www.monero.how/)

Save file (Ctrl+S / Cmd+S)

### Step 3: Start Mining (30 seconds)

**Windows:**
```bash
# Activate environment
venv\Scripts\activate

# Start bot
python main.py
```

**Linux/macOS:**
```bash
# Activate environment
source venv/bin/activate

# Start bot
python main.py
```

**Expected output:**
```
[INFO] Mining Bot Starting...
[INFO] Loading configuration...
[INFO] Initializing hardware monitor...
[INFO] Starting XMRig...
[INFO] Dashboard running on http://localhost:5000
```

Mining is now running! ⛏️

## 🖥️ Monitor Your Mining (1 minute)

### Dashboard (Recommended)

Open your browser:
```
http://localhost:5000
```

You'll see:
- **Hash Rate** - Hashes per second (H/s)
- **Temperature** - CPU/GPU temperature
- **Shares** - Accepted/rejected work
- **Earnings** - Daily/lifetime totals
- **Charts** - Real-time graphs

### Command Line (Alternative)

```bash
# Current stats
curl http://localhost:5000/api/stats | python -m json.tool

# Miner only
curl http://localhost:5000/api/miner/stats | python -m json.tool

# Earnings
curl http://localhost:5000/api/earnings/summary | python -m json.tool
```

## ✅ Verify Mining Started

Look for these signs:

1. **Dashboard shows hash rate** (not 0)
2. **"accepted" shares** in logs
3. **CPU/GPU usage** increased
4. **Temperature increased** slightly

Example log output:
```
[INFO] Hash Rate: 1250 H/s
[INFO] Accepted: 5 shares (Rejected: 0)
[INFO] CPU: 45°C, RAM: 256MB
[INFO] Current earnings: $0.02 today
```

## 🎮 Stop Mining

```bash
# Press Ctrl+C in the terminal

# Or from dashboard
# Click "Stop" button
```

Mining will stop gracefully.

## 🚀 Next: 24/7 Mining (Without Terminal)

### Option A: Windows Service (Windows Only)

```bash
# Right-click install_service.bat → Run as Administrator
# Or from PowerShell (as Admin):
.\install_service.bat

# Mining now runs in background automatically!

# View dashboard: http://localhost:5000
```

### Option B: Docker (All Platforms)

```bash
# Start
docker-compose up -d

# View logs
docker-compose logs -f

# View dashboard: http://localhost:5000

# Stop
docker-compose down
```

### Option C: Scheduled Task (Windows)

Create task to run on startup:
```bash
# PowerShell (as Admin)
$trigger = New-ScheduledTaskTrigger -AtStartup
$action = New-ScheduledTaskAction -Execute "python" -Argument "main.py" -WorkingDirectory "C:\path\to\mining_bot"
Register-ScheduledTask -TaskName "Mining Bot" -Trigger $trigger -Action $action -RunLevel Highest
```

## 💰 Expected Earnings

**CPU Mining Only:**
- Dual-core: $0.10-0.50 per day
- 8-core: $0.50-2.00 per day
- High-end (16+ core): $2-5+ per day

**With GPU:**
- Mid-range GPU: +$3-10 per day
- High-end GPU: +$10-30 per day

*Prices vary with electricity cost and current XMR price*

## 🔧 Check Settings

Default configuration is optimized. To customize:

```bash
# Edit .env
nano .env  # Linux/macOS
notepad .env  # Windows

# Key settings:
CPU_THREADS=auto          # Auto-detect cores
FLASK_PORT=5000           # Dashboard port
PRIMARY_POOL=pool.supportxmr.com:3333
WITHDRAWAL_THRESHOLD=0.01 # Auto-withdraw at 0.01 XMR
```

Then restart (Ctrl+C and python main.py)

## 🚨 Troubleshooting

### Only 1-4 hour runtime expected:

**"Hash rate is 0"**
- ✅ Check pool connection: `ping pool.supportxmr.com`
- ✅ Check .env wallet address is valid
- ✅ Check logs: `tail logs/mining_bot_*.log`
- ✅ Restart: `Ctrl+C` then `python main.py`

**"Port 5000 already in use"**
- Change in .env: `FLASK_PORT=5001`
- Or kill process: `lsof -i :5000` (Linux) / `netstat -ano | findstr :5000` (Windows)

**"High CPU but low hash rate"**
- CPU is probably thermally throttling
- Reduce CPU_THREADS in .env
- improve ventilation/cooling

**"XMRig won't start"**
- Run `python test_setup.py`
- Check antivirus isn't blocking xmrig/
- Verify XMRig exists: `ls xmrig/`
- Restart and check logs

**"Can't find Python 3.10"**
```bash
# Verify Python version
python --version  # Must show 3.10+

# If not, download from python.org
```

## 📊 Dashboard Features

### Main Sections
1. **Statistics** - Current mining stats
2. **Settings** - Configure bot (advanced)
3. **History** - View past earnings
4. **Hardware** - CPU/GPU monitoring
5. **Logs** - Real-time log viewer

### Controls
- **Restart Miner** - Graceful restart of XMRig
- **Stop Miner** - Stop mining temporarily
- **Update Config** - Change settings on-the-fly

## 🎯 Common First Questions

**Q: Is it safe?**
- ✅ Open source code, no secrets
- ✅ Mining pools are legitimate (SupportXMR is trusted)
- ✅ Only communicates with pool servers

**Q: Will it damage my hardware?**
- ⚠️ Higher temps but within safe limits
- ✅ Auto-throttle prevents overheating
- ✅ Thermal warnings available

**Q: How do I withdraw earnings?**
- ✅ Auto-withdrawal at threshold (0.01 XMR default)
- ✅ Or manual withdrawal from pool dashboard

**Q: Can I mine on multiple machines?**
- ✅ Yes! Run setup on each machine with same wallet

**Q: Why mine Monero?**
- ASIC-resistant algorithm
- Fair to CPU/GPU miners
- Private transactions
- Active community

## 📈 Next Steps

After 1 hour of mining verify in dashboard:
1. ✅ Hash rate showing (not 0)
2. ✅ Shares being accepted
3. ✅ Earnings accumulating
4. ✅ Temperature in safe range

Then optimize:
- Adjust CPU cores for better hash/heat balance
- Enable GPU if available
- Set up 24/7 mining (Windows Service or Docker)
- Configure email alerts
- Monitor daily stats

## 📚 Full Documentation

- [Deployment Guide](DEPLOYMENT.md) - All setup options
- [Configuration Guide](README.md) - All settings explained
- [Docker Setup](DOCKER.md) - Container deployment
- [Troubleshooting](SOLUCION_ERRORES.md) - Common issues

## ⚡ Super Quick Command Cheat Sheet

```bash
# First time
python setup.py

# Start mining
python main.py  # (activate venv first)

# Stop mining
Ctrl+C

# 24/7 Windows
.\install_service.bat  # (as Admin)

# 24/7 Docker
docker-compose up -d

# Dashboard
http://localhost:5000

# View stats
curl http://localhost:5000/api/stats | python -m json.tool

# Logs
tail -f logs/mining_bot_latest.log
```

---

**That's it! You're now mining! ⛏️💰**

Have questions? Check [Troubleshooting](SOLUCION_ERRORES.md) or [Full Deployment Guide](DEPLOYMENT.md).
