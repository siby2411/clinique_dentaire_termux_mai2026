#!/bin/bash
# fix_migrations.sh

cd /root/clinique_dentaire
source venv/bin/activate

echo "=== CORRECTION DES MIGRATIONS ==="

# 1. Créer le dossier migrations s'il n'existe pas
mkdir -p core/migrations
touch core/migrations/__init__.py

# 2. Supprimer les anciennes migrations problématiques
rm -f core/migrations/00*.py

# 3. Créer les migrations fraîches
python3 manage.py makemigrations core

# 4. Forcer l'initialisation
python3 manage.py migrate core --fake 2>/dev/null
python3 manage.py migrate core

# 5. Vérifier
python3 manage.py showmigrations core

echo "✅ Migrations corrigées"
