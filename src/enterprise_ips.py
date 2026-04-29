import json
import time
import os
import requests
from datetime import datetime

WEBHOOK_URL = 'https://discord.com/api/webhooks/1482989802239557814/JDUgwRetmvlJ-QyF41Ocdk0D8TyMquYMvb-Qw47DFhGlrL_YFXri44381nIywhmZeRwl'
LOG_FILE = '/var/log/suricata/eve.json'

def send_alert(data):
    # Extract data with fallbacks
    sig = data.get('alert', {}).get('signature', 'Unknown Signature')
    src_ip = data.get('src_ip', '0.0.0.0')
    dest_port = data.get('dest_port', 'N/A')
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    # Create the professional Rich