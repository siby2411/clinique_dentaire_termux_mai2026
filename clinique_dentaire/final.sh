#!/bin/bash
# omega_final_working.sh

LOG_DIR="/root/logs_apps"
HTDOCS="/root/shared/htdocs"

mkdir -p "$LOG_DIR"

echo "===================================================="
echo "🚀 OMEGA BUSINESS SUITE - VERSION FINALE"
echo "===================================================="

# 1. PostgreSQL
echo ""
echo "🐘 1. POSTGRESQL..."
su - postgres -c "/usr/lib/postgresql/16/bin/pg_ctl -D /var/lib/postgresql/16/main start" 2>/dev/null
sleep 3

# 2. Nettoyage
echo "🧹 2. NETTOYAGE..."
pkill -f "manage.py runserver" 2>/dev/null
pkill -f cloudflared 2>/dev/null
sleep 2

# 3. Lancement
echo "🚀 3. LANCEMENT..."

# Scanner (port 8000)
cd $HTDOCS/scanner2026
source venv/bin/activate
nohup python3 manage.py runserver 0.0.0.0:8000 > $LOG_DIR/scanner.log 2>&1 &
echo "   ✅ Scanner (port 8000)"

# Analyse (port 8001)
cd /root/analyse_medicale
source venv/bin/activate
nohup python3 manage.py runserver 0.0.0.0:8001 > $LOG_DIR/analyse.log 2>&1 &
echo "   ✅ Analyse médicale (port 8001)"

# Radiologie (port 8002)
cd /root/cabinet_radiologie
source venv/bin/activate
nohup python3 manage.py runserver 0.0.0.0:8002 > $LOG_DIR/radio.log 2>&1 &
echo "   ✅ Cabinet radiologie (port 8002)"

# Dentaire (port 8003)
cd /root/clinique_dentaire
source venv/bin/activate
nohup python3 manage.py runserver 0.0.0.0:8003 > $LOG_DIR/dentaire.log 2>&1 &
echo "   ✅ Clinique dentaire (port 8003)"

sleep 10

# 4. Tunnels
echo ""
echo "🌐 4. TUNNELS..."
nohup cloudflared tunnel --url http://localhost:8000 > $LOG_DIR/tunnel_scanner.log 2>&1 &
nohup cloudflared tunnel --url http://localhost:8001 > $LOG_DIR/tunnel_analyse.log 2>&1 &
nohup cloudflared tunnel --url http://localhost:8002 > $LOG_DIR/tunnel_radio.log 2>&1 &
nohup cloudflared tunnel --url http://localhost:8003 > $LOG_DIR/tunnel_dentaire.log 2>&1 &
echo "   ✅ 4 tunnels"

sleep 30

# 5. URLs
echo ""
echo "===================================================="
echo "🌍 URLS D'ACCÈS"
echo "===================================================="

for app in scanner analyse radio dentaire; do
    log="$LOG_DIR/tunnel_${app}.log"
    if [ -f "$log" ]; then
        url=$(grep -o 'https://[-a-z0-9]*\.trycloudflare\.com' "$log" | head -1)
        if [ -n "$url" ]; then
            echo "🔗 $app: $url"
        fi
    fi
done

echo "===================================================="
