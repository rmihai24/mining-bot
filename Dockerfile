FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    wget \
    unzip \
    tar \
    gzip \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p logs xmrig

# Download XMRig
RUN wget -q https://github.com/xmrig/xmrig/releases/download/v6.20.0/xmrig-6.20.0-linux-x64.tar.gz \
    && tar -xzf xmrig-6.20.0-linux-x64.tar.gz \
    && mv xmrig-6.20.0/* xmrig/ \
    && rm -rf xmrig-6.20.0 xmrig-6.20.0-linux-x64.tar.gz \
    && chmod +x xmrig/xmrig

# Expose dashboard port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:5000/health')" || exit 1

# Run mining bot
CMD ["python", "main.py"]
