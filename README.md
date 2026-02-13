# Automation & Monitoring Suite

A collection of operational tools for cluster management and financial data monitoring.

## Elasticsearch Cluster Management (Case A)

Deploy and manage a 3-node Elasticsearch cluster with SSH access and Ansible automation.

**Features:**
- **Automated Deployment**: `docker-compose` setup for a 3-node ES cluster.
- **Infrastructure Management**: Ansible playbooks included for node provisioning and configuration.
- **Direct Access**: Pre-configured SSH keys for node management.

### Usage

**Deploy Cluster:**
```bash
cd case-a
docker-compose up -d --build
```

**Verify Status:**
```bash
curl http://localhost:9200/_cluster/health?pretty
```

**Manage via Ansible:**
```bash
cd case-a/ansible
ansible-playbook -i inventory.ini playbook.yml
```

---

## BTC/USDT Price Monitor (Case B)

Real-time Bitcoin price tracking service connected to Binance API. Monitors price fluctuations and logs changes.

**Features:**
- **Live Tracking**: Fetches real-time BTC/USDT data.
- **Change Detection**: Calculates and displays price movements (percentage/absolute).
- **Persistent Logging**: Automatically records price history to `price_log.txt`.

### Usage

**Run via Docker:**
```bash
cd case-b
docker-compose up -d --build
docker logs -f btc-monitor
```

**Run Locally:**
```bash
cd case-b
pip install -r requirements.txt
python btc_monitor.py
```
