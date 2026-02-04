#!/usr/bin/env python3
"""
Network Security Monitor Dashboard
By Aakash Gujja

Real-time web interface for monitoring network traffic and security threats.
"""

from flask import Flask, render_template, jsonify
import sqlite3
import os
from datetime import datetime
import json

app = Flask(__name__)

# Database configuration
DB_PATH = 'network_monitor.db'

def init_db():
    """Initialize database with sample data"""
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()

        # Traffic table
        c.execute('''CREATE TABLE IF NOT EXISTS traffic
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      timestamp TEXT,
                      source_ip TEXT,
                      dest_ip TEXT,
                      protocol TEXT,
                      port INTEGER,
                      packet_size INTEGER)''')

        # Threats table
        c.execute('''CREATE TABLE IF NOT EXISTS threats
                     (id INTEGER PRIMARY KEY AUTOINCREMENT,
                      timestamp TEXT,
                      threat_type TEXT,
                      severity TEXT,
                      source_ip TEXT,
                      description TEXT,
                      action_taken TEXT)''')

        # Add sample data
        threats_data = [
            (datetime.now().isoformat(), 'Port Scan', 'High', '192.168.1.50',
             'Port scanning detected from suspicious IP', 'IP Blocked'),
            (datetime.now().isoformat(), 'Large Packet', 'Medium', '10.0.0.15',
             'Packet size exceeded 1500 bytes threshold', 'Logged'),
            (datetime.now().isoformat(), 'DDoS Attack', 'Critical', '203.0.113.45',
             'SYN flood attack detected - 10000 packets/sec', 'IP Blocked'),
            (datetime.now().isoformat(), 'Suspicious Traffic', 'Low', '172.16.0.8',
             'Unusual traffic pattern detected', 'Monitored'),
        ]
        c.executemany('''INSERT INTO threats
                        (timestamp, threat_type, severity, source_ip, description, action_taken)
                        VALUES (?,?,?,?,?,?)''', threats_data)

        traffic_data = [
            (datetime.now().isoformat(), '192.168.1.100', '8.8.8.8', 'TCP', 443, 1200),
            (datetime.now().isoformat(), '192.168.1.101', '1.1.1.1', 'UDP', 53, 512),
            (datetime.now().isoformat(), '192.168.1.102', '93.184.216.34', 'TCP', 80, 1400),
        ]
        c.executemany('''INSERT INTO traffic
                        (timestamp, source_ip, dest_ip, protocol, port, packet_size)
                        VALUES (?,?,?,?,?,?)''', traffic_data)

        conn.commit()
        conn.close()

def get_stats():
    """Get dashboard statistics"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    stats = {}

    c.execute('SELECT COUNT(*) FROM traffic')
    stats['total_packets'] = c.fetchone()[0]

    c.execute('SELECT COUNT(*) FROM threats')
    stats['total_threats'] = c.fetchone()[0]

    c.execute('SELECT severity, COUNT(*) FROM threats GROUP BY severity')
    stats['by_severity'] = dict(c.fetchall())

    c.execute('SELECT threat_type, COUNT(*) FROM threats GROUP BY threat_type')
    stats['by_type'] = dict(c.fetchall())

    c.execute('SELECT protocol, COUNT(*) FROM traffic GROUP BY protocol')
    stats['by_protocol'] = dict(c.fetchall())

    c.execute('SELECT COUNT(DISTINCT source_ip) FROM traffic')
    stats['unique_sources'] = c.fetchone()[0]

    conn.close()
    return stats

def get_recent_threats(limit=10):
    """Get recent threats"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT * FROM threats ORDER BY id DESC LIMIT ?', (limit,))
    threats = c.fetchall()
    conn.close()
    return threats

def get_top_attackers(limit=5):
    """Get top attacking IPs"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''SELECT source_ip, COUNT(*) as count
                 FROM threats
                 GROUP BY source_ip
                 ORDER BY count DESC
                 LIMIT ?''', (limit,))
    attackers = c.fetchall()
    conn.close()
    return attackers

@app.route('/')
def index():
    """Main dashboard page"""
    stats = get_stats()
    recent_threats = get_recent_threats(10)
    top_attackers = get_top_attackers(5)
    return render_template('dashboard.html',
                          stats=stats,
                          threats=recent_threats,
                          attackers=top_attackers)

@app.route('/api/stats')
def api_stats():
    """API endpoint for statistics"""
    return jsonify(get_stats())

@app.route('/api/threats')
def api_threats():
    """API endpoint for threats"""
    threats = get_recent_threats(50)
    return jsonify([{
        'id': t[0],
        'timestamp': t[1],
        'type': t[2],
        'severity': t[3],
        'source_ip': t[4],
        'description': t[5],
        'action': t[6]
    } for t in threats])

if __name__ == '__main__':
    init_db()
    print("=" * 70)
    print("Network Security Monitor Dashboard")
    print("By Aakash Gujja")
    print("=" * 70)
    print("\nStarting dashboard on http://localhost:5001")
    print("Press CTRL+C to stop\n")
    app.run(debug=True, host='0.0.0.0', port=5001)
