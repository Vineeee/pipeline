#!/bin/bash
set -e

echo "================================================"
echo "  Configuration Environnement Django Local"
echo "================================================"
echo ""

# Verifier Python
if ! command -v python3 &> /dev/null; then
    echo "[ERREUR] Python 3 n'est pas installe"
    echo "Installez Python 3.11+ depuis https://www.python.org/downloads/"
    exit 1
fi

# Environnement virtuel
if [ ! -d ".venv" ]; then
    echo "[1/6] Creation environnement virtuel..."
    python3 -m venv .venv
else
    echo "[1/6] Environnement virtuel deja present"
fi

# Activer environnement
echo "[2/6] Activation environnement virtuel..."
source .venv/bin/activate

# Installer dependances
echo "[3/6] Installation des dependances..."
pip install --upgrade pip --quiet
pip install -r requirements/local.txt --quiet

# Fichier .env
if [ ! -f ".env" ]; then
    echo "[4/6] Creation fichier .env..."
    cp .env.example .env
    # Generer SECRET_KEY aleatoire
    SECRET_KEY=$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')
    echo "SECRET_KEY=$SECRET_KEY" >> .env
else
    echo "[4/6] Fichier .env deja present"
fi

# Migrations
echo "[5/6] Application des migrations..."
python manage.py migrate --noinput

# Pre-commit
echo "[6/6] Installation pre-commit hooks..."
pre-commit install

echo ""
echo "================================================"
echo "  CONFIGURATION TERMINEE !"
echo "================================================"
echo ""
echo "Prochaines etapes :"
echo "  1. Creer un superutilisateur : python manage.py createsuperuser"
echo "  2. Lancer le serveur         : python manage.py runserver"
echo "  3. Lancer les tests          : pytest"
echo ""
