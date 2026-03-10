# Phase 4 - Configuration Base de Données et Installation Locale ✅

## Résumé

Cette phase configure l'environnement de développement local **sans Docker** pour rester léger et simple. Le projet utilise **SQLite en développement** et **PostgreSQL en production** (Render).

## Pourquoi pas Docker en développement ?

✅ **Simplicité** : Pas d'installation Docker Desktop (lourd, 4GB+)  
✅ **Rapidité** : Démarrage instantané avec `python manage.py runserver`  
✅ **Légèreté** : SQLite intégré, pas de conteneurs  
✅ **Flexibilité** : Option PostgreSQL locale si besoin  

> **Note** : Le CI/CD (GitHub Actions Phase 5) utilise Docker dans le cloud pour les tests, mais cela ne concerne pas votre machine locale.

## Ce qui a été créé

### 1. Scripts d'Installation Automatique

#### scripts/setup_local.bat (Windows)
Script PowerShell qui :
- ✅ Vérifie Python installé
- ✅ Crée environnement virtuel `.venv`
- ✅ Installe toutes les dépendances
- ✅ Copie `.env.example` → `.env`
- ✅ Applique les migrations Django
- ✅ Installe pre-commit hooks

**Utilisation** :
```cmd
cd c:\Users\joe\dev\django\pipeline
scripts\setup_local.bat
```

#### scripts/setup_local.sh (Linux/macOS)
Version Linux/macOS avec fonctionnalités identiques + génération automatique de `SECRET_KEY` aléatoire.

**Utilisation** :
```bash
cd /path/to/pipeline
chmod +x scripts/setup_local.sh
./scripts/setup_local.sh
```

### 2. Configuration Base de Données

#### SQLite (Défaut - Recommandé dev)

**config/settings/local.py** :
```python
# Si DATABASE_URL n'est pas défini dans .env
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

**Avantages** :
- Aucune installation requise
- Fichier unique `db.sqlite3`
- Parfait pour prototypage
- Suffisant pour petite équipe

**Limitations** :
- Pas de JSONField, ArrayField PostgreSQL-spécifiques
- Performance limitée pour gros volumes

#### PostgreSQL Local (Optionnel)

**Installation** :

**Windows** :
1. Télécharger PostgreSQL 15+ : https://www.postgresql.org/download/windows/
2. Installer avec pgAdmin 4
3. Créer base via SQL Shell :
   ```sql
   CREATE DATABASE django_dev;
   CREATE USER django WITH PASSWORD 'django';
   GRANT ALL PRIVILEGES ON DATABASE django_dev TO django;
   ```

**macOS** :
```bash
brew install postgresql@15
brew services start postgresql@15
createdb django_dev
psql django_dev -c "CREATE USER django WITH PASSWORD 'django';"
psql django_dev -c "GRANT ALL PRIVILEGES ON DATABASE django_dev TO django;"
```

**Linux** :
```bash
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo -u postgres createdb django_dev
sudo -u postgres psql -c "CREATE USER django WITH PASSWORD 'django';"
```

**Activer PostgreSQL** :

Décommenter dans `.env` :
```env
DATABASE_URL=postgres://django:django@localhost:5432/django_dev
```

### 3. Configuration Cache

#### Cache en mémoire (Défaut)

**config/settings/local.py** :
```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}
```

Pas de Redis requis en développement. Le cache est stocké en mémoire Python.

#### Redis Local (Optionnel)

**Windows (via WSL2)** :
```bash
wsl -d Ubuntu
sudo apt install redis-server
sudo service redis-server start
```

**macOS** :
```bash
brew install redis
brew services start redis
```

**Activer Redis** :

Décommenter dans `.env` :
```env
REDIS_URL=redis://localhost:6379/0
```

### 4. Fichier .env.example

Configuration par défaut pour développement léger :

```env
# Django
DEBUG=True
SECRET_KEY=your-secret-key-change-in-production-must-be-50-chars-min
DJANGO_SETTINGS_MODULE=config.settings.local
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (SQLite par defaut - decommenter pour PostgreSQL)
# DATABASE_URL=postgres://django:django@localhost:5432/django_dev

# Redis (optionnel - decommenter si installe)
# REDIS_URL=redis://localhost:6379/0

# Email (developpement)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

# API CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8080

# Sentry (laisser vide en dev)
SENTRY_DSN=

# Environment
ENVIRONMENT=local
```

## Installation et Démarrage

### Méthode Automatique (Recommandé)

**Windows** :
```cmd
cd c:\Users\joe\dev\django\pipeline
scripts\setup_local.bat
```

**Linux/macOS** :
```bash
./scripts/setup_local.sh
```

Puis :
```bash
python manage.py createsuperuser
python manage.py runserver
```

### Méthode Manuelle

```bash
# 1. Créer environnement virtuel
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # Linux/macOS

# 2. Installer dépendances
pip install --upgrade pip
pip install -r requirements/local.txt

# 3. Créer fichier .env
copy .env.example .env      # Windows
cp .env.example .env        # Linux/macOS
# Éditer .env et définir SECRET_KEY unique

# 4. Appliquer migrations
python manage.py migrate

# 5. Créer superutilisateur
python manage.py createsuperuser

# 6. Installer pre-commit
pre-commit install

# 7. Lancer serveur
python manage.py runserver
```

## Commandes Utiles

### Serveur de Développement

```bash
# Lancer serveur (http://localhost:8000)
python manage.py runserver

# Sur autre port
python manage.py runserver 8080

# Accessible réseau local
python manage.py runserver 0.0.0.0:8000
```

### Base de Données

```bash
# Créer migrations
python manage.py makemigrations

# Appliquer migrations
python manage.py migrate

# Afficher SQL généré
python manage.py sqlmigrate users 0001

# Shell Django
python manage.py shell

# Shell amélioré (avec django-extensions)
python manage.py shell_plus

# Voir état migrations
python manage.py showmigrations
```

### Tests

```bash
# Lancer tous les tests
pytest

# Avec couverture
pytest --cov --cov-report=html

# Tests verbeux
pytest -v

# Tests parallèles
pytest -n auto

# Tests spécifiques
pytest tests/test_users.py
pytest tests/test_api_users.py::TestUserRegistration
pytest -k "test_user_creation"
```

### Code Quality

```bash
# Formater code
black apps/ config/ tests/

# Trier imports
isort apps/ config/ tests/

# Linter
ruff check apps/ config/
ruff check --fix apps/ config/

# Type checking
mypy apps/ config/

# Pre-commit sur tous fichiers
pre-commit run --all-files
```

### Gestion des Apps

```bash
# Créer nouvelle app
python manage.py startapp nom_app apps/nom_app

# Collecter fichiers statiques
python manage.py collectstatic

# Créer superutilisateur
python manage.py createsuperuser

# Charger fixtures
python manage.py loaddata fixtures/initial_data.json
```

## Endpoints Disponibles

Après `python manage.py runserver` :

- **Admin Django** : http://localhost:8000/admin/
- **API Users** : http://localhost:8000/api/users/
- **Swagger Docs** : http://localhost:8000/api/schema/swagger-ui/
- **ReDoc** : http://localhost:8000/api/redoc/
- **API Schema** : http://localhost:8000/api/schema/

## Dépannage

### "Python n'est pas reconnu"

**Solution** : Installer Python 3.11+ depuis https://www.python.org/downloads/  
Cocher "Add Python to PATH" lors de l'installation.

### "pip n'est pas reconnu"

**Solution** :
```bash
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

### "ModuleNotFoundError: No module named 'apps'"

**Solution** : Vérifier que vous êtes à la racine du projet et dans l'environnement virtuel :
```bash
cd c:\Users\joe\dev\django\pipeline
.venv\Scripts\activate
```

### Erreur "SECRET_KEY not defined"

**Solution** : Créer fichier `.env` depuis `.env.example` :
```bash
copy .env.example .env
```
Puis éditer `.env` et définir une SECRET_KEY unique.

### Base de données verrouillée (SQLite)

**Solution** : Fermer tous les terminaux/shells Django actifs :
```bash
# Lister processus Python
tasklist | findstr python      # Windows
ps aux | grep python           # Linux/macOS

# Tuer le processus
taskkill /PID <pid> /F         # Windows
kill -9 <pid>                  # Linux/macOS
```

### Tests échouent avec "database locked"

**Solution** : Ajouter `--reuse-db` à pytest :
```bash
pytest --reuse-db
```

Ou forcer réinitialisation :
```bash
pytest --create-db
```

## Différences SQLite vs PostgreSQL

### Features manquantes en SQLite

❌ **JSONField** : Limité (pas de requêtes complexes)  
❌ **ArrayField** : Non supporté  
❌ **Full-text search** : Basique comparé à PostgreSQL  
❌ **Transactions DDL** : Migrations moins sûres  

### Recommandations

✅ **Développement rapide** : SQLite suffit  
✅ **Tests CI/CD** : PostgreSQL (GitHub Actions)  
✅ **Staging/Production** : PostgreSQL (Render)  

Si vous utilisez JSONField/ArrayField :
- Installer PostgreSQL localement OU
- Éviter ces champs en développement, tester en staging

## Prochaines Étapes

**Après Phase 4, vous pouvez** :

1. ✅ **Développer localement** : Créer apps, modèles, vues, tests
2. ✅ **Tester** : `pytest --cov`
3. ✅ **Committer** : Git + pre-commit hooks automatiques
4. ⏭️ **Phase 5** : Configurer CI/CD GitHub Actions
5. ⏭️ **Phase 6** : Déployer sur Render (production)

## Configuration actuelle du projet

- ✅ Python : Environnement virtuel `.venv` créé
- ✅ Base de données : SQLite `db.sqlite3` (léger)
- ✅ Cache : En mémoire (pas de Redis requis)
- ✅ Email : Console backend (emails affichés dans terminal)
- ✅ Tests : pytest-django configuré
- ✅ Pre-commit : Hooks installés (Ruff: linting + formatage + imports)

---

✅ **Phase 4 terminée avec succès !**

Le projet est maintenant prêt pour le développement local sans Docker.
