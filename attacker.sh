#!/bin/bash

# Target URL (Your Streamlit/App port)
TARGET="http://localhost:8501"

ATTACKS=(
    "GET /login?user=admin&pass='OR'1'='1'--" # SQL Injection
    "GET /search?q=<script>alert('XSS')</script>" # Cross-Site Scripting
    "GET /../../../../etc/passwd" # Path Traversal
    "GET /admin?cmd=rm%20-rf%20/" # Command Injection
    "GET /shell?payload=$(echo 'whoami' | base64)" # Base64 Obfuscation
    "GET /api/v1/debug?file=config.php" # File Inclusion
)

USER_AGENTS=(
    "Mozilla/5.0 (Nikto/2.1.6)"
    "sqlmap/1.4.11#stable"
    "Nmap Scripting Engine"
    "Vanguard-Scanner-Test"
)

echo "[*] Auto-Attacker Initialized. Launching attacks every 10s..."

while true; do
    # Pick a random attack and a random user-agent
    ATTACK=${ATTACKS[$RANDOM % ${#ATTACKS[@]}]}
    UA=${USER_AGENTS[$RANDOM % ${#USER_AGENTS[@]}]}
    
    echo "[!] Launching: $ATTACK (UA: $UA)"
    
    # Execute the attack via curl
    curl -s -A "$UA" "$TARGET$ATTACK" > /dev/null
    
    sleep 10
done
