FROM ubuntu:22.04

# Install dependencies
RUN apt-get update && apt-get install -y \
    suricata \
    python3 \
    python3-pip \
    iptables \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python libraries
COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt

# Set working directory
WORKDIR /opt/ai_ips

# Copy the project structure
COPY . .

# Final Command: Use the new /configs and /src paths
CMD rm -f /var/run/suricata.pid && \
    suricata -i eth0 -k none -c configs/suricata.yaml -D && \
    python3 -u src/enterprise_ips.py
