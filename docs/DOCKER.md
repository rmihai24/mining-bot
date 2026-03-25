# 🐳 Mining Bot - Docker Setup

Complete guide to running Mining Bot in Docker containers.

## Quick Start with Docker

### Prerequisites

1. **Install Docker**
   - Windows: [Docker Desktop](https://www.docker.com/products/docker-desktop)
   - Linux: `sudo apt-get install docker.io docker-compose`
   - macOS: [Docker Desktop](https://www.docker.com/products/docker-desktop)

2. **Configure .env**
   ```bash
   cp .env.example .env
   # Edit .env with your wallet address
   ```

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

## Using Docker Compose (Recommended)

### Quick Start

```bash
# Start mining bot
docker-compose up -d

# View logs
docker-compose logs -f

# Stop bot
docker-compose down
```

### Manage

```bash
# View status
docker-compose ps

# View logs
docker-compose logs -f mining-bot

# Restart
docker-compose restart

# Stop and remove
docker-compose down

# Remove volumes too (careful!)
docker-compose down -v
```

## Configuration

### Environment Variables

Edit `.env` file before starting:

```env
WALLET_ADDRESS=your_monero_wallet_here
PRIMARY_POOL=pool.supportxmr.com:3333
SECONDARY_POOL=xmrvsbeast.com:3333
USE_CPU=true
USE_GPU=false
FLASK_PORT=5000
```

### Volumes

Docker container mounts:

```yaml
volumes:
  - ./logs:/app/logs           # Log files
  - ./earnings.db:/app/earnings.db  # Earnings database
  - ./.env:/app/.env:ro        # Configuration (read-only)
```

## GPU Support

### NVIDIA GPU

1. **Install nvidia-docker**
   ```bash
   # Ubuntu
   distribution=$(. /etc/os-release;echo $ID$VERSION_ID)
   curl -s -L https://nvidia.github.io/nvidia-docker/gpgkey | sudo apt-key add -
   curl -s -L https://nvidia.github.io/nvidia-docker/$distribution/nvidia-docker.list | \
     sudo tee /etc/apt/sources.list.d/nvidia-docker.list
   sudo apt-get update && sudo apt-get install -y nvidia-docker2
   sudo systemctl restart docker
   ```

2. **Update docker-compose.yml**
   ```yaml
   mining-bot:
     runtime: nvidia
     deploy:
       resources:
         reservations:
           devices:
             - driver: nvidia
               count: 1
               capabilities: [gpu]
   ```

3. **Update .env**
   ```env
   USE_GPU=true
   GPU_DEVICES=0
   ```

4. **Start**
   ```bash
   docker-compose up -d
   ```

## Networking

### Access Dashboard

- Local machine: `http://localhost:5000`
- Other machines: `http://<your-ip>:5000`

### Port Forwarding

If running on remote server:

```bash
# SSH port forward
ssh -L 5000:localhost:5000 user@remote_server

# Then access at: http://localhost:5000
```

## Resource Limits

### CPU Limits

```yaml
services:
  mining-bot:
    deploy:
      resources:
        limits:
          cpus: '4'           # Max 4 CPU cores
          memory: 2G          # Max 2GB RAM
        reservations:
          cpus: '2'           # Reserve 2 cores
          memory: 1G          # Reserve 1GB RAM
```

### Memory Limits

```yaml
services:
  mining-bot:
    environment:
      - PYTHONUNBUFFERED=1
    deploy:
      resources:
        limits:
          memory: 1G
```

## Monitoring

### View Container Logs

```bash
# Last 100 lines
docker-compose logs --tail=100 mining-bot

# Follow logs (live)
docker-compose logs -f mining-bot

# Search logs
docker-compose logs mining-bot | grep "Hash Rate"
```

### Container Stats

```bash
# Monitor resources
docker stats mining-bot

# Check health
docker ps --format "{{.Names}}: {{.Status}}"
```

### Access Dashboard

```bash
# Check if dashboard is running
curl http://localhost:5000/health

# View real-time stats
curl http://localhost:5000/api/stats | jq
```

## Backup and Recovery

### Backup Data

```bash
# Backup earnings database
docker cp mining-bot:/app/earnings.db ./earnings.db.backup

# Backup logs
docker cp mining-bot:/app/logs ./logs.backup
```

### Restore Data

```bash
# Restore database
docker cp ./earnings.db.backup mining-bot:/app/earnings.db

# Restart container
docker-compose restart
```

## Troubleshooting

### Container Won't Start

```bash
# Check logs for errors
docker-compose logs mining-bot

# Verify .env exists
ls -la .env

# Check Docker daemon
docker ps
```

### High CPU Usage

```bash
# Check resource usage
docker stats mining-bot

# Limit resources in docker-compose.yml
# Set CPU cores limit
```

### Dashboard Not Accessible

```bash
# Check if port is exposed
docker port mining-bot

# Test locally
docker exec mining-bot curl http://localhost:5000

# Check firewall
sudo iptables -L -n | grep 5000
```

### XMRig Not Running

```bash
# Check logs
docker-compose logs mining-bot

# Verify XMRig binary exists
docker exec mining-bot ls -la xmrig/

# Test XMRig manually
docker exec mining-bot ./xmrig/xmrig --help
```

## Advanced Usage

### Multiple Instances

```bash
# docker-compose-multiple.yml
version: '3.8'
services:
  mining-bot-1:
    build: .
    container_name: mining-bot-1
    ports:
      - "5000:5000"
    env_file:
      - .env.bot1
  
  mining-bot-2:
    build: .
    container_name: mining-bot-2
    ports:
      - "5001:5000"
    env_file:
      - .env.bot2
```

Run:
```bash
docker-compose -f docker-compose-multiple.yml up -d
```

### Auto-restart on Failure

Default in docker-compose:
```yaml
services:
  mining-bot:
    restart: always  # Restart on failure
```

Other options:
```yaml
restart: no              # Don't restart
restart: always          # Always restart
restart: unless-stopped  # Restart unless explicitly stopped
restart: on-failure      # Restart only on non-zero exit
restart: on-failure:5    # Restart max 5 times
```

## Production Deployment

### Use Docker Swarm

```bash
# Initialize swarm
docker swarm init

# Deploy stack
docker stack deploy -c docker-compose.yml mining

# View services
docker service ls

# Update service
docker service update --force mining_mining-bot
```

### Use Kubernetes

```bash
# Install kubectl
# Create deployment.yaml with mining-bot specs
# Apply:
kubectl apply -f deployment.yaml

# Monitor:
kubectl get pods
kubectl logs pod/mining-bot-xxxx -f
```

## Performance Tips

1. **Use named volumes** for better performance
   ```yaml
   volumes:
     logs:
       driver: local
   ```

2. **Use .dockerignore** to exclude unnecessary files
   ```
   .git
   .env.example
   README.md
   *.md
   ```

3. **Multi-stage builds** for smaller images

4. **Resource limits** to prevent OOM

## Security

### Security Best Practices

1. **Private wallet address**
   - Don't expose in logs
   - Use .env with read-only mount

2. **Network isolation**
   - Use internal networks for container communication
   - Only expose necessary ports

3. **Image scanning**
   ```bash
   docker scan mining-bot:latest
   ```

4. **Regular updates**
   ```bash
   docker pull --all-tags mining-bot
   docker-compose pull
   ```

---

**Happy mining with Docker! 🐳⛏️**
