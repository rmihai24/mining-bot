# 🚀 Mining Bot - Quick Start Guide

## 5 Minute Setup

### 1. Copy Configuration
```bash
cp .env.example .env
```

### 2. Edit `.env` file
Add your Monero wallet:
```env
WALLET_ADDRESS=your_monero_wallet_address
PRIMARY_POOL=pool.supportxmr.com:3333
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download XMRig
- Windows: Download from https://github.com/xmrig/xmrig/releases
- Extract to `./xmrig/` folder
- Verify: `ls xmrig/xmrig.exe`

### 5. Run Bot
```bash
python main.py
```

### 6. Access Dashboard
Open browser: `http://localhost:5000`

---

## 📊 Expected Output

When bot starts correctly:
```
[XXXX-XX-XX XX:XX:XX] [MiningBot] [INFO] ============================================================
[XXXX-XX-XX XX:XX:XX] [MiningBot] [INFO] 🚀 MINING BOT STARTING
[XXXX-XX-XX XX:XX:XX] [MiningBot] [INFO] ============================================================
[XXXX-XX-XX XX:XX:XX] [MiningBot] [INFO] Wallet: 4123456789...
[XXXX-XX-XX XX:XX:XX] [MiningBot] [INFO] Primary Pool: pool.supportxmr.com:3333
[XXXX-XX-XX XX:XX:XX] [HardwareMonitor] [INFO] CPU: 3600MHz (cores: 8, threads: 16)
[XXXX-XX-XX XX:XX:XX] [MinerController] [INFO] ✅ XMRig started (PID: 12345)
[XXXX-XX-XX XX:XX:XX] [MiningBot] [INFO] 🌐 Dashboard running at http://0.0.0.0:5000
```

---

## 🔍 Verify Mining

1. **Dashboard**: http://localhost:5000
   - Check hash rate > 0 H/s
   - CPU temperature displaying
   - Shares showing accepted/rejected

2. **Pool Dashboard**: https://supportxmr.com/dashboard
   - Enter your wallet address
   - Should show your connected workers
   - Check "last share" time (recent = working)

3. **Logs**: Check `logs/miningbot.log`
   - Look for errors marked with ❌
   - Hash rate updates every cycle

---

## ⚠️ Common Issues

**Hash rate = 0:**
- Check pool connectivity: `ping pool.supportxmr.com`
- Verify firewall allows outbound 3333/TCP
- Check wallet address in `.env` is valid

**XMRig won't start:**
- Verify XMRig exists: `ls ./xmrig/xmrig.exe`
- Try running manually: `./xmrig/xmrig --help`
- Check Windows antivirus blocking it

**Dashboard not accessible:**
- Port 5000 in use? Try: `FLASK_PORT=8080` in .env
- Firewall blocking? Allow port in Windows Firewall

**High temperatures:**
- Reduce CPU intensity (performance vs efficiency)
- Improve case ventilation
- Disable if temps exceed `MAX_CPU_TEMP`

---

## 💡 Tips

- **First miner**: Start with CPU mining only (`USE_CPU=true`)
- **GPU mining**: Requires extra drivers, use after CPU works
- **24/7 mining**: Run on dedicated machine for best results
- **Monitor**: Check dashboard daily for any issues
- **Earnings**: Pool pays out when balance > 0.30 XMR

---

## 📞 Need Help?

1. Check logs: `tail -f logs/miningbot.log`
2. Verify configuration: `cat .env`
3. Test pool directly: Visit https://supportxmr.com/dashboard
4. Check network: `ping pool.supportxmr.com`

---

**Let's get mining! ⛏️**
