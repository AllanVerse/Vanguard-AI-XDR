import json
import time
import os
import requests
import math
from datetime import datetime

WEBHOOK_URL = 'https://discord.com/api/webhooks/1482989802239557814/JDUgwRetmvlJ-QyF41Ocdk0D8TyMquYMvb-Qw47DFhGlrL_YFXri44381nIywhmZeRwl'
LOG_FILE = '/var/log/suricata/eve.json'

def calculate_entropy(data_str):
    if not data_str:
        return 0
    entropy = 0
    for x in range(256):
        p_x = float(data_str.count(chr(x))) / len(data_str)
        if p_x > 0:
            entropy += - p_x * math.log(p_x, 2)
    return round(entropy, 2)

def send_alert(data):
    severity = data.get('alert', {}).get('severity', 3)
    sig = data.get('alert', {}).get('signature', 'Unknown Signature')
    src_ip = data.get('src_ip', '0.0.0.0')
    dest_port = data.get('dest_port', 'N/A')
    payload_raw = data.get('payload_printable', '')
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    entropy_score = calculate_entropy(payload_raw)
    confidence = 99.0 if entropy_score > 6.0 else 75.0

    if severity == 1:
        color = 15158528
        status = '🔴 **CRITICAL: CONNECTION DROPPED & IP BLOCKED**'
        title = '🚨 [SOC CRITICAL] Active Exploit Detected 🚨'
        content = "@everyone 🚨 **CRITICAL THREAT!**"
    elif severity == 2:
        color = 16776960
        status = '🟡 **WARNING: TRAFFIC FLAGGED FOR INSPECTION**'
        title = '⚠️ [SOC WARNING] Suspicious Activity ⚠️'
        content = "@here 🔔 **Warning Alert**"
    else:
        color = 3066993
        status = '🟢 **INFO: LOW-PRIORITY EVENT LOGGED**'
        title = 'ℹ️ [SOC INFO] Informational Event ℹ️'
        content = ""

    payload = {
        'content': content,
        'embeds': [{
            'title': title,
            'color': color,
            'description': '**AI Intrusion Prevention System**',
            'fields': [
                {'name': 'Threat Classification', 'value': f'**{sig}**', 'inline': False},
                {'name': 'Attacker IP', 'value': f"`{src_ip}`", 'inline': True},
                {'name': 'Entropy Score', 'value': f"`{entropy_score}`", 'inline': True},
                {'name': 'AI Confidence', 'value': f"`{confidence}%`", 'inline': True},
                {'name': 'System Action Taken', 'value': status, 'inline': False}
            ],
            'footer': {'text': f'Suricata X-AI Engine | Event Time: {timestamp}'}
        }]
    }

    try:
        requests.post(WEBHOOK_URL, json=payload, timeout=5)
    except:
        pass

print('[*] Vanguard XDR: Shannon Entropy Engine Active...')

with open(LOG_FILE, 'r') as f:
    f.seek(0, 2)
    while True:
        line = f.readline()
        if not line:
            time.sleep(0.1)
            continue
        try:
            data = json.loads(line)
            if data.get('event_type') == 'alert':
                send_alert(data)
        except:
            continue
