# Network Security Monitor

**By Aakash Gujja**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)

Real-time network intrusion detection system with machine learning-based anomaly detection and custom web dashboard.

**Built by:** Aakash Gujja, Information Security Manager
**Contact:** gujja.aakash333@gmail.com
**LinkedIn:** [linkedin.com/in/aakash-g-a27039182](https://linkedin.com/in/aakash-g-a27039182)

---

## 👋 Welcome External Users!

**Want to monitor your network for security threats?** This IDS is free and open-source!

### Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Blackk-Lotus/network-security-monitor.git
   cd network-security-monitor
   ```

2. **Install dependencies:**
   ```bash
   pip install scapy flask pandas numpy
   ```

3. **Run the monitor (requires admin/sudo):**
   ```bash
   sudo python3 ids_network_monitor.py
   ```

4. **View the dashboard:**
   ```bash
   python dashboard.py
   # Open http://localhost:5000
   ```

**Need help?** Contact me:
- 📧 Email: gujja.aakash333@gmail.com
- 💼 LinkedIn: [Aakash Gujja](https://linkedin.com/in/aakash-g-a27039182)

---

## 🎯 Key Features

### Real-Time Monitoring
- **Packet Capture**: Live network traffic analysis using Scapy
- **Protocol Analysis**: HTTP, DNS, TCP, UDP, ICMP inspection
- **Bandwidth Monitoring**: Track data transfer rates
- **Connection Tracking**: Monitor active connections

### Threat Detection
- **Anomaly Detection**: Statistical analysis for unusual patterns
- **Port Scanning Detection**: Identify reconnaissance attempts
- **DDoS Detection**: Recognize flood attacks
- **Suspicious IP Detection**: Blacklist management
- **Large Packet Detection**: Flag packets > 1500 bytes
- **Repetitive Traffic Detection**: Identify potential attacks

### Automated Response
- **IP Blocking**: Automatic firewall rules for malicious IPs
- **Alert System**: Real-time notifications
- **Incident Logging**: Comprehensive security logs
- **Quarantine Mode**: Isolate suspicious traffic

### Web Dashboard
- **Real-time Visualization**: Live traffic graphs
- **Threat Map**: Geographic visualization of attacks
- **Alert Timeline**: Chronological security events
- **Statistics**: Traffic analysis and metrics
- **Report Generation**: PDF/CSV exports

## 🔍 Detection Capabilities

### Network Threats
- Port scanning attempts
- SYN flood attacks
- UDP flood attacks
- ICMP flood (ping flood)
- ARP spoofing
- DNS tunneling
- DDoS attacks

### Behavioral Analysis
- Unusual packet sizes
- Abnormal traffic patterns
- Suspicious port access
- Repeated connection attempts
- Protocol violations

## 📊 Dashboard Features

- **Live Traffic Monitor**: Real-time packet flow visualization
- **Threat Analytics**: Severity-based threat classification
- **Top Attackers**: Most active malicious IPs
- **Protocol Distribution**: Traffic breakdown by protocol
- **Alert Management**: Review and manage security alerts
- **Historical Data**: Trends and pattern analysis

## 🛠️ Usage Examples

### Basic Monitoring
```bash
# Start monitoring with default settings
sudo python3 ids_network_monitor.py
```

### Custom Configuration
```bash
# Monitor specific interface
sudo python3 ids_network_monitor.py --interface eth0

# Set packet threshold
sudo python3 ids_network_monitor.py --threshold 100

# Enable verbose logging
sudo python3 ids_network_monitor.py --verbose
```

### Dashboard
```bash
# Launch web interface
python dashboard.py

# Access at http://localhost:5000
```

## 📋 Requirements

- Python 3.8 or higher
- Administrator/root privileges (for packet capture)
- Network interface in promiscuous mode (optional)

### Dependencies
- **Scapy**: Packet manipulation and capture
- **Flask**: Web dashboard framework
- **Pandas**: Data analysis
- **NumPy**: Statistical calculations
- **Matplotlib**: Visualization (optional)

## 📖 Documentation

### How It Works

1. **Packet Capture**: Captures all network packets on specified interface
2. **Analysis**: Examines packet headers and payloads for anomalies
3. **Detection**: Applies statistical models and signatures to identify threats
4. **Response**: Takes automated actions (blocking, logging, alerting)
5. **Reporting**: Logs incidents and updates dashboard

### Log Files

- `ids_logs.log`: Main security event log
- `blocked_ips.txt`: List of blocked IP addresses
- `traffic_stats.json`: Traffic statistics

### Architecture

```
Network Traffic → Packet Capture → Analysis Engine → Detection Rules → Response Actions
                                                    ↓
                                               Dashboard ← Database ← Logger
```

## 🔒 Security Best Practices

- Run with minimal necessary privileges
- Review logs regularly
- Keep signatures updated
- Configure appropriate thresholds
- Monitor dashboard for alerts
- Backup logs periodically

## ⚠️ Important Notes

**Legal Disclaimer:**
- Only monitor networks you own or have permission to monitor
- Unauthorized network monitoring may be illegal
- This tool is for educational and authorized security testing only

**System Requirements:**
- May require elevated privileges (sudo/admin)
- Can generate high CPU usage during heavy traffic
- Requires sufficient disk space for logs

## 🤝 About This Project

This network security monitor builds upon open-source IDS concepts with significant custom enhancements including:
- Advanced anomaly detection algorithms
- Custom web dashboard
- Enhanced reporting and visualization
- Multi-protocol support
- Automated response capabilities

**See [CONTRIBUTIONS.md](CONTRIBUTIONS.md) for full details on my custom enhancements.**

## 📞 Get Help

Having issues? I'm here to help!

- **Email**: gujja.aakash333@gmail.com
- **LinkedIn**: [Aakash Gujja](https://linkedin.com/in/aakash-g-a27039182)
- **GitHub Issues**: Report bugs or request features
- **Portfolio**: https://github.com/Blackk-Lotus

## 📝 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Credits

Built by Aakash Gujja, inspired by open-source IDS projects and enhanced with custom features for enterprise-grade network security monitoring.

---

**Stay vigilant! Monitor your network! 🛡️**
