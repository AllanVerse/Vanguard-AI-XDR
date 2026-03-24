# 🛡️ Vanguard AI-XDR: Explainable Intrusion Prevention System

**Vanguard AI-XDR** is a next-generation, dockerized Intrusion Prevention System (IPS) that combines signature-based detection (Suricata) with a tiered AI Threat Matrix. Unlike "black-box" security tools, Vanguard provides **Explainable AI (XAI)**, logging the specific network features (Entropy, Packet Length, Frequency) that triggered a defensive action.

---

### 🛡️ Key Features

* **Hybrid Threat Detection:** Combines Suricata's deep packet inspection with a Scikit-Learn Random Forest model.
* **Explainable AI (XAI):** Every block includes a technical reason (e.g., "High Entropy + Suspicious Payload") to reduce false positives.
* **Active Mitigation:** Automatically updates `iptables` to drop malicious traffic in real-time.
* **Dual-Mode Alerting:** * **Online:** Real-time rich-embed alerts via Discord Webhooks.
    * **Offline:** Persistent "Vault" logging for air-gapped forensic analysis.
* **Live Dashboard:** Streamlit-powered UI for visualizing threat levels and network health.
* **Containerized Architecture:** Fully portable deployment using `docker-compose`.

---

### 🏗️ Project Architecture

```text
├── configs/           # Suricata system & logging configurations
├── research/          # AI Model training, PCAPs, and attack simulations
├── src/               # Core Logic
│   ├── enterprise_ips.py   # The "Brain" (AI Engine & Mitigation)
│   ├── dashboard.py        # Streamlit UI
│   └── osint_module.py     # IP Geolocation & Threat Intelligence
├── logs/              # Persistent vault for alerts and raw traffic data
└── Dockerfile         # Ubuntu-based security environment
cat << 'EOF' > README.md
# 🛡️ Vanguard AI-XDR: Explainable Intrusion Prevention System

**Vanguard AI-XDR** is a next-generation, dockerized Intrusion Prevention System (IPS) that combines signature-based detection (Suricata) with a tiered AI Threat Matrix. Unlike "black-box" security tools, Vanguard provides **Explainable AI (XAI)**, logging the specific network features (Entropy, Packet Length, Frequency) that triggered a defensive action.

---

### 🛡️ Key Features

* **Hybrid Threat Detection:** Combines Suricata's deep packet inspection with a Scikit-Learn Random Forest model.
* **Explainable AI (XAI):** Every block includes a technical reason (e.g., "High Entropy + Suspicious Payload") to reduce false positives.
* **Active Mitigation:** Automatically updates `iptables` to drop malicious traffic in real-time.
* **Dual-Mode Alerting:**
    * **Online:** Real-time rich-embed alerts via Discord Webhooks.
    * **Offline:** Persistent "Vault" logging for air-gapped forensic analysis.
* **Live Dashboard:** Streamlit-powered UI for visualizing threat levels and network health.
* **Containerized Architecture:** Fully portable deployment using `docker-compose`.

---

### 🏗️ Project Architecture

```text
├── configs/           # Suricata system & logging configurations
├── research/          # AI Model training, PCAPs, and attack simulations
├── src/               # Core Logic
│   ├── enterprise_ips.py   # The "Brain" (AI Engine & Mitigation)
│   ├── dashboard.py        # Streamlit UI
│   └── osint_module.py     # IP Geolocation & Threat Intelligence
├── logs/              # Persistent vault for alerts and raw traffic data
└── Dockerfile         # Ubuntu-based security environment
🛠️ Technology StackNetwork: Suricata (IDS/IPS Engine), Iptables (Firewall Control)AI/ML: Scikit-Learn, Pandas, NumPyDevOps: Docker, Docker-Compose, BashFrontend: StreamlitMonitoring: Discord API🚀 Quick Start1. Clone the Repository```bashgit clone https://github.com/AllanVerse/Vanguard-AI-XDR.gitcd Vanguard-AI-XDR```2. Launch the Stack```bashsudo docker-compose up -d --build```3. View the DashboardAccess the live threat feed at `http://localhost:8501`.🧠 The Vanguard Threat MatrixThe AI evaluates traffic across three critical tiers:TierFocusRed FlagsReconnaissanceScanners & ProbingUnusual User-Agents, Nmap signaturesExploitationActive AttacksDirectory Traversal (`../`), SQLi patternsExfiltrationData TheftHigh Entropy payloads, MTU anomaliesExample XAI Log Entry:`[CRITICAL] Blocking 192.168.1.50 - Data Exfiltration | Score: 0.94 | Reasoning: High Data Entropy (Potential Encryption) + Excessive Payload Length`EOF
git add README.md
git commit -m "docs: finalized professional README with full architecture 🛡️📖"
git push
