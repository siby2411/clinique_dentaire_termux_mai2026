#!/bin/bash

echo "===================================================="
echo "🐘 POSTGRESQL (MODE PROOT STABLE)"
echo "===================================================="

echo "🚀 Restart PostgreSQL..."
service postgresql restart

sleep 3

# Test réel PostgreSQL (IMPORTANT)
echo "🔍 Test connexion réelle..."

su - postgres -c "psql -c '\l'" > /dev/null 2>&1

if [ $? -eq 0 ]; then
    echo "✅ PostgreSQL fonctionne correctement"
else
    echo "❌ ERREUR: PostgreSQL ne répond pas"
    exit 1
fi

echo "===================================================="
echo "✅ PostgreSQL prêt"
echo "===================================================="
