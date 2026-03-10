# Pipeline de Développement Django Complet
## De la Conception à la Mise en Production

**Date**: 5 mars 2026  
**Type de projet**: Application Django MVP avec API REST  
**Infrastructure**: Cloud managé (Render/Railway)  
**Équipe**: 3-5 développeurs  

---

## Table des Matières

1. [Vue d'ensemble](#vue-densemble)
2. [Phases d'implémentation](#phases-dimplémentation)
3. [Structure du projet](#structure-du-projet)
4. [Stack technologique](#stack-technologique)
5. [Vérifications par phase](#vérifications-par-phase)
6. [Décisions architecturales](#décisions-architecturales)
7. [Guides de configuration](#guides-de-configuration)
8. [Considérations futures](#considérations-futures)

---

## Vue d'ensemble

### Objectif
Mettre en place un pipeline de développement moderne et automatisé pour une application Django avec API REST, permettant un déploiement sécurisé et rapide de la conception jusqu'à la mise en production.

### Approche
Pipeline progressif en 10 phases privilégiant la simplicité et l'automatisation. Utilise les outils modernes 2024-2026 (Ruff au lieu de flake8, Render/Railway au lieu de Heroku, GitHub Actions pour CI/CD).

### Philosophie
- **Automatisation maximale**: CI/CD, tests, déploiements
- **Qualité du code**: Linting, formatage, tests avec couverture 80%+
- **Sécurité dès le début**: HTTPS, secrets management, audit Django
- **Simplicité**: Cloud managé pour éviter complexité DevOps early-stage
- **Cohérence dev/prod**: Docker + PostgreSQL même en local

---

## Phases d'implémentation

### Phase 1: Initialisation du projet (Foundation)

#### 1.1 Créer la structure modulaire Django

**Objectif**: Structure organisée et scalable avec séparation des environnements.

**Actions**:
- Créer architecture modulaire avec apps séparées
- Settings multi-environnements (`base.py`, `local.py`, `production.py`)
- Requirements par environnement (`base.txt`, `local.txt`, `production.txt`)
- Fichier `.env.example` pour variables d'environnement

**Commandes**:
```bash
# Créer projet Django
django-admin startproject config .

# Réorganiser settings
mkdir config/settings
mv config/settings.py config/settings/base.py

# Créer dossier apps
mkdir apps
touch apps/__init__.py

# Créer structure requirements
mkdir requirements
touch requirements/base.txt requirements/local.txt requirements/production.txt
```

**Fichiers créés**:
- `config/settings/base.py` - Paramètres communs
- `config/settings/local.py` - Développement local
- `config/settings/production.py` - Production
- `apps/` - Applications métier
- `requirements/` - Dépendances par environnement
- `.env.example` - Template variables d'environnement

#### 1.2 Configurer Django REST Framework

**Objectif**: API REST moderne avec authentification JWT, pagination, filtrage.

**Installation** (`requirements/base.txt`):
```txt
Django>=5.0
djangorestframework>=3.14
djangorestframework-simplejwt>=5.3
django-filter>=23.5
django-cors-headers>=4.3
dj-database-url>=2.1
django-environ>=0.11
psycopg2-binary>=2.9
```

**Configuration** (`config/settings/base.py`):
```python
INSTALLED_APPS = [
    # Django apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third party
    'rest_framework',
    'rest_framework_simplejwt',
    'django_filters',
    'corsheaders',

    # Local apps
    'apps.users',
    'apps.core',
]

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/hour',
        'user': '1000/hour'
    }
}

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # En premier
    'django.middleware.security.SecurityMiddleware',
    # ... autres middlewares
]
```

#### 1.3 Initialiser Git avec stratégie de branches

**Objectif**: Versionning propre avec workflow Git adapté à l'équipe.

**Commandes**:
```bash
git init
git add .
git commit -m "feat: initial Django project setup"
git branch develop
git remote add origin <URL_REPO>
git push -u origin main
git push -u origin develop
```

**Fichier `.gitignore`**:
```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/
ENV/

# Django
*.log
db.sqlite3
db.sqlite3-journal
/media
/staticfiles

# Environment
.env
.env.local
.env.*.local

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Testing
.coverage
htmlcov/
.pytest_cache/
```

**Stratégie de branches**:
- `main` → Production (protégée, déploiement auto)
- `develop` → Staging (protégée, déploiement auto)
- `feature/*` → Développement fonctionnalités
- `bugfix/*` → Corrections de bugs
- `hotfix/*` → Corrections urgentes production

---

### Phase 2: Qualité de code et standards

#### 2.1 Configurer linting et formatage

**Objectif**: Standards de code homogènes et automatisés.

**Installation** (`requirements/local.txt`):
```txt
-r base.txt

# Code quality
ruff>=0.3.0
mypy>=1.8

# Django stubs for mypy
django-stubs>=4.2
djangorestframework-stubs>=3.14
```

**Configuration** (`pyproject.toml`):
```toml
[tool.ruff]
line-length = 88
target-version = "py311"
select = [
    "E",      # pycodestyle errors
    "W",      # pycodestyle warnings
    "F",      # pyflakes
    "I",      # isort
    "B",      # flake8-bugbear
    "C4",     # flake8-comprehensions
    "DJ",     # flake8-django
    "UP",     # pyupgrade
    "SIM",    # flake8-simplify
]
ignore = ["E501"]  # line too long (handled by ruff format)
exclude = [
    "migrations/",
    ".venv/",
    "__pycache__/",
]

[tool.ruff.lint.per-file-ignores]
"__init__.py" = ["F401"]

[tool.ruff.format]
quote-style = "double"
indent-style = "space"

[tool.ruff.lint.isort]
known-first-party = ["apps", "config"]

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = false
plugins = ["mypy_django_plugin.main"]

[[tool.mypy.overrides]]
module = "*.migrations.*"
ignore_errors = true

[tool.django-stubs]
django_settings_module = "config.settings.local"
```

**Commandes de vérification**:
```bash
# Formatage et tri des imports
ruff format apps/ config/

# Linting
ruff check apps/ config/

# Type checking
mypy apps/ config/
```

#### 2.2 Mettre en place pre-commit hooks

**Objectif**: Valider le code automatiquement avant chaque commit.

**Installation**:
```bash
pip install pre-commit
pre-commit install
```

**Configuration** (`.pre-commit-config.yaml`):
```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.3.0
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format

  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-json
      - id: check-merge-conflict
      - id: check-added-large-files
        args: ['--maxkb=1000']
      - id: debug-statements

  - repo: https://github.com/adamchainz/django-upgrade
    rev: 1.15.0
    hooks:
      - id: django-upgrade
        args: [--target-version, "5.0"]

  - repo: https://github.com/psf/black
    rev: 24.1.0
    hooks:
      - id: black
        language_version: python3.11

  - repo: https://github.com/pycqa/isort
    rev: 5.13.2
    hooks:
      - id: isort
```

**Test des hooks**:
```bash
pre-commit run --all-files
```

---

### Phase 3: Tests automatisés

#### 3.1 Configurer pytest-django avec coverage

**Objectif**: Suite de tests robuste avec couverture minimale de 80%.

**Installation** (`requirements/local.txt`):
```txt
# Tests
pytest>=8.0
pytest-django>=4.7
pytest-cov>=4.1
pytest-xdist>=3.5  # Tests parallèles
factory-boy>=3.3
faker>=22.0
hypothesis>=6.92  # Property-based testing
```

**Configuration** (`pytest.ini`):
```ini
[pytest]
DJANGO_SETTINGS_MODULE = config.settings.local
python_files = tests.py test_*.py *_tests.py
python_classes = Test*
python_functions = test_*
testpaths = tests apps
addopts =
    --cov=apps
    --cov-report=html
    --cov-report=term-missing:skip-covered
    --cov-report=xml
    --cov-fail-under=80
    --strict-markers
    --strict-config
    --reuse-db
    -v
    -n auto
markers =
    slow: marks tests as slow
    integration: marks tests as integration tests
    unit: marks tests as unit tests

[coverage:run]
source = apps
omit =
    */migrations/*
    */tests.py
    */test_*.py
    */__init__.py
    manage.py

[coverage:report]
precision = 2
show_missing = True
skip_covered = False
exclude_lines =
    pragma: no cover
    def __repr__
    raise AssertionError
    raise NotImplementedError
    if __name__ == .__main__.:
    if TYPE_CHECKING:
```

**Structure de tests**:
```
tests/
├── __init__.py
├── conftest.py           # Fixtures globales
├── factories.py          # Factory Boy factories
├── test_users.py         # Tests utilisateurs
└── integration/
    └── test_api.py       # Tests d'intégration API
```

#### 3.2 Créer tests de base pour API

**Fixtures globales** (`tests/conftest.py`):
```python
import pytest
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.fixture
def api_client():
    """Client API REST Framework."""
    return APIClient()


@pytest.fixture
def authenticated_client(api_client, user):
    """Client API authentifié."""
    api_client.force_authenticate(user=user)
    return api_client


@pytest.fixture
def user(db):
    """Utilisateur de test."""
    return User.objects.create_user(
        email='test@example.com',
        password='testpass123'
    )


@pytest.fixture
def admin_user(db):
    """Administrateur de test."""
    return User.objects.create_superuser(
        email='admin@example.com',
        password='adminpass123'
    )
```

**Factories** (`tests/factories.py`):
```python
import factory
from factory.django import DjangoModelFactory
from django.contrib.auth import get_user_model

User = get_user_model()


class UserFactory(DjangoModelFactory):
    class Meta:
        model = User

    email = factory.Faker('email')
    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    is_active = True

    @factory.post_generation
    def password(self, create, extracted, **kwargs):
        if not create:
            return

        if extracted:
            self.set_password(extracted)
        else:
            self.set_password('defaultpass123')
```

**Tests API** (`tests/test_users.py`):
```python
import pytest
from rest_framework import status
from django.urls import reverse
from tests.factories import UserFactory


@pytest.mark.django_db
class TestUserAPI:
    """Tests pour l'API utilisateurs."""

    def test_user_registration(self, api_client):
        """Test création d'utilisateur via API."""
        url = reverse('user-list')
        data = {
            'email': 'newuser@example.com',
            'password': 'securepass123',
            'first_name': 'Test',
            'last_name': 'User'
        }
        response = api_client.post(url, data, format='json')

        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['email'] == data['email']
        assert 'password' not in response.data

    def test_user_login(self, api_client, user):
        """Test authentification JWT."""
        url = reverse('token_obtain_pair')
        data = {
            'email': 'test@example.com',
            'password': 'testpass123'
        }
        response = api_client.post(url, data, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert 'access' in response.data
        assert 'refresh' in response.data

    def test_user_detail_authenticated(self, authenticated_client, user):
        """Test récupération profil utilisateur authentifié."""
        url = reverse('user-detail', kwargs={'pk': user.pk})
        response = authenticated_client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['email'] == user.email

    def test_user_detail_unauthenticated(self, api_client, user):
        """Test accès refusé pour utilisateur non authentifié."""
        url = reverse('user-detail', kwargs={'pk': user.pk})
        response = api_client.get(url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
```

**Commandes de test**:
```bash
# Lancer tous les tests
pytest

# Tests avec couverture
pytest --cov

# Tests parallèles
pytest -n auto

# Tests spécifiques
pytest tests/test_users.py::TestUserAPI::test_user_registration

# Rapport HTML de couverture
pytest --cov --cov-report=html
open htmlcov/index.html
```

---

### Phase 4: Configuration Base de Données et Installation Locale

> **Note**: Cette phase n'utilise **pas Docker** pour le développement local afin de rester léger et simple. Le CI/CD (Phase 5) utilise Docker dans GitHub Actions, mais cela ne concerne pas votre machine locale.

#### 4.1 Choix de la base de données en développement

**Option 1 (Recommandée) : SQLite en local, PostgreSQL en production**
- ✅ Simple et léger, aucune installation supplémentaire
- ✅ Démarrage immédiat après `pip install`
- ✅ Idéal pour prototypage et petite équipe
- ⚠️ Nécessite attention aux différences SQL lors des migrations (éviter JSONField, ArrayField en dev)

**Option 2 : PostgreSQL en local (cohérence dev/prod)**
- ✅ Même base de données en développement et production
- ✅ Tests de migrations réalistes
- ✅ Toutes les features PostgreSQL disponibles
- ❌ Installation et configuration requises

**Choix pour ce projet** : **SQLite en développement** (simplicité), **PostgreSQL en production** (Render).

#### 4.2 Configuration Base de Données

**Configuration settings/local.py** :
```python
from .base import *

DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1', '0.0.0.0']

# SQLite pour développement (simple et léger)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Cache en mémoire (pas de Redis requis en dev)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}

# Email backend console
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Development tools
INSTALLED_APPS += [
    'django_extensions',
    'debug_toolbar',
]

MIDDLEWARE += [
    'debug_toolbar.middleware.DebugToolbarMiddleware',
]

INTERNAL_IPS = ['127.0.0.1', 'localhost']

# CORS permissif en dev
CORS_ALLOW_ALL_ORIGINS = True

# Logging verbeux
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}
```

**Configuration settings/base.py** :
```python
import environ
import dj_database_url

env = environ.Env()

# Base de données (PostgreSQL en production, override dans local.py/production.py)
DATABASES = {
    'default': dj_database_url.config(
        default='sqlite:///db.sqlite3',  # Fallback SQLite
        conn_max_age=600,
        conn_health_checks=True,
    )
}
```

#### 4.3 Installation PostgreSQL Locale (Optionnel - Option 2)

Si vous préférez PostgreSQL même en développement :

**Windows** :
1. Télécharger PostgreSQL 15+ depuis https://www.postgresql.org/download/windows/
2. Installer avec pgAdmin 4 inclus
3. Créer base de données via pgAdmin ou SQL Shell :
   ```sql
   CREATE DATABASE django_dev;
   CREATE USER django WITH PASSWORD 'django';
   GRANT ALL PRIVILEGES ON DATABASE django_dev TO django;
   ```

**macOS** :
```bash
# Avec Homebrew
brew install postgresql@15
brew services start postgresql@15

# Créer base et utilisateur
createdb django_dev
psql django_dev -c "CREATE USER django WITH PASSWORD 'django';"
psql django_dev -c "GRANT ALL PRIVILEGES ON DATABASE django_dev TO django;"
```

**Linux (Ubuntu/Debian)** :
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql

# Créer base et utilisateur
sudo -u postgres createdb django_dev
sudo -u postgres psql -c "CREATE USER django WITH PASSWORD 'django';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE django_dev TO django;"
```

**Puis mettre à jour .env** :
```env
DATABASE_URL=postgres://django:django@localhost:5432/django_dev
```

#### 4.4 Installation Redis Locale (Optionnel)

**Si vous avez besoin de Redis en développement** :

**Windows** :
- Via WSL2 : `wsl -d Ubuntu` puis `sudo apt install redis-server && sudo service redis-server start`
- Ou télécharger depuis : https://github.com/microsoftarchive/redis/releases

**macOS** :
```bash
brew install redis
brew services start redis
```

**Linux** :
```bash
sudo apt install redis-server
sudo systemctl start redis
```

**Alternative sans Redis en dev** (déjà configuré dans local.py) :
```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
    }
}
```

#### 4.5 Scripts d'Initialisation Automatique

**Script Windows** (`scripts/setup_local.bat`) :
```batch
@echo off
echo ================================================
echo   Configuration Environnement Django Local
echo ================================================
echo.

REM Vérifier si Python est installé
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python n'est pas installé ou pas dans PATH
    echo Installez Python 3.11+ depuis https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Créer environnement virtuel
if not exist ".venv" (
    echo [1/6] Creation environnement virtuel...
    python -m venv .venv
) else (
    echo [1/6] Environnement virtuel deja present
)

REM Activer environnement
echo [2/6] Activation environnement virtuel...
call .venv\Scripts\activate.bat

REM Installer dépendances
echo [3/6] Installation des dependances...
python -m pip install --upgrade pip --quiet
pip install -r requirements\local.txt --quiet

REM Configuration .env
if not exist ".env" (
    echo [4/6] Creation fichier .env...
    copy .env.example .env >nul
    echo SECRET_KEY=dev-secret-key-change-in-production>> .env
) else (
    echo [4/6] Fichier .env deja present
)

REM Migrations
echo [5/6] Application des migrations...
python manage.py migrate --noinput

REM Pre-commit hooks
echo [6/6] Installation pre-commit hooks...
pre-commit install

echo.
echo ================================================
echo   CONFIGURATION TERMINEE !
echo ================================================
echo.
echo Prochaines etapes :
echo   1. Creer un superutilisateur : python manage.py createsuperuser
echo   2. Lancer le serveur         : python manage.py runserver
echo   3. Lancer les tests          : pytest
echo.
pause
```

**Script Linux/macOS** (`scripts/setup_local.sh`) :
```bash
#!/bin/bash
set -e

echo "================================================"
echo "  Configuration Environnement Django Local"
echo "================================================"
echo ""

# Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "[ERREUR] Python 3 n'est pas installé"
    echo "Installez Python 3.11+ depuis https://www.python.org/downloads/"
    exit 1
fi

# Environnement virtuel
if [ ! -d ".venv" ]; then
    echo "[1/6] Création environnement virtuel..."
    python3 -m venv .venv
else
    echo "[1/6] Environnement virtuel déjà présent"
fi

# Activer environnement
echo "[2/6] Activation environnement virtuel..."
source .venv/bin/activate

# Installer dépendances
echo "[3/6] Installation des dépendances..."
pip install --upgrade pip --quiet
pip install -r requirements/local.txt --quiet

# Fichier .env
if [ ! -f ".env" ]; then
    echo "[4/6] Création fichier .env..."
    cp .env.example .env
    # Générer SECRET_KEY aléatoire
    SECRET_KEY=$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')
    echo "SECRET_KEY=$SECRET_KEY" >> .env
else
    echo "[4/6] Fichier .env déjà présent"
fi

# Migrations
echo "[5/6] Application des migrations..."
python manage.py migrate --noinput

# Pre-commit
echo "[6/6] Installation pre-commit hooks..."
pre-commit install

echo ""
echo "================================================"
echo "  CONFIGURATION TERMINÉE !"
echo "================================================"
echo ""
echo "Prochaines étapes :"
echo "  1. Créer un superutilisateur : python manage.py createsuperuser"
echo "  2. Lancer le serveur         : python manage.py runserver"
echo "  3. Lancer les tests          : pytest"
echo ""
```

**Rendre exécutable (Linux/macOS)** :
```bash
chmod +x scripts/setup_local.sh
```

#### 4.6 Initialisation Manuelle Projet Local

Si vous préférez les commandes manuelles :

```bash
# 1. Créer et activer environnement virtuel
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # macOS/Linux

# 2. Installer dépendances
pip install --upgrade pip
pip install -r requirements/local.txt

# 3. Configuration environnement
copy .env.example .env      # Windows
cp .env.example .env        # macOS/Linux
# Éditer .env et définir SECRET_KEY

# 4. Appliquer migrations
python manage.py migrate

# 5. Créer superutilisateur
python manage.py createsuperuser

# 6. Installer pre-commit hooks
pre-commit install

# 7. Lancer serveur de développement
python manage.py runserver
```

#### 4.7 Fichier .env.example mis à jour

```env
# Django
DEBUG=True
SECRET_KEY=your-secret-key-change-in-production
DJANGO_SETTINGS_MODULE=config.settings.local
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (décommenter pour PostgreSQL local)
# DATABASE_URL=postgres://django:django@localhost:5432/django_dev

# Redis (décommenter si Redis installé localement)
# REDIS_URL=redis://localhost:6379/0

# Email (développement)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

# API
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8080

# Sentry (laisser vide en dev)
SENTRY_DSN=
```

#### 4.8 Commandes Utiles Développement

```bash
# Lancer serveur
python manage.py runserver

# Lancer sur autre port
python manage.py runserver 8080

# Accessible sur réseau local
python manage.py runserver 0.0.0.0:8000

# Shell Django
python manage.py shell

# Shell Django amélioré (avec django-extensions)
python manage.py shell_plus

# Créer nouvelle app
python manage.py startapp nom_app apps/nom_app

# Lancer tests
pytest
pytest -v                    # Verbose
pytest --cov                 # Avec coverage
pytest -n auto              # Parallèle
pytest tests/test_users.py  # Fichier spécifique

# Formater code
ruff format apps/ config/ tests/

# Linter
ruff check apps/ config/
ruff check --fix apps/ config/

# Pre-commit sur tous les fichiers
pre-commit run --all-files
```

---

### Phase 5: CI/CD Pipeline (GitHub Actions)

> **Note importante** : Le CI/CD utilise Docker (services PostgreSQL/Redis) car il s'exécute sur les runners GitHub dans le cloud. Cela n'a **aucun impact** sur votre environnement de développement local qui n'utilise pas Docker. Cette configuration est standard et recommandée pour les tests automatisés.

#### 5.1 Workflow GitHub Actions - Tests et Linting

**Fichier** (`.github/workflows/ci.yml`):
```yaml
name: CI - Tests & Linting

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

env:
  PYTHON_VERSION: "3.11"

jobs:
  lint:
    name: Code Quality
    runs-on: ubuntu-latest

    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: ${{ env.PYTHON_VERSION }}
          cache: 'pip'

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements/local.txt

      - name: Lint with Ruff
        run: ruff check apps/ config/

      - name: Format check with Black
        run: black --check apps/ config/

      - name: Import sort check
        run: isort --check-only apps/ config/

      - name: Type check with mypy
        run: mypy apps/ config/
        continue-on-error: true

  test:
    name: Tests (Python ${{ matrix.python-version }})
    runs-on: ubuntu-latest

    strategy:
      matrix:
        python-version: ["3.11", "3.12"]

    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_DB: test_db
          POSTGRES_USER: postgres
          POSTGRES_PASSWORD: postgres
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432

      redis:
        image: redis:7
        options: >-
          --health-cmd "redis-cli ping"
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 6379:6379

    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
          cache: 'pip'

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements/local.txt

      - name: Run migrations
        env:
          DATABASE_URL: postgresql://postgres:postgres@localhost:5432/test_db
          REDIS_URL: redis://localhost:6379/0
        run: python manage.py migrate

      - name: Run tests with coverage
        env:
          DATABASE_URL: postgresql://postgres:postgres@localhost:5432/test_db
          REDIS_URL: redis://localhost:6379/0
          SECRET_KEY: test-secret-key-for-ci
        run: pytest --cov --cov-report=xml --cov-report=term-missing

      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v3
        with:
          file: ./coverage.xml
          fail_ci_if_error: false

  security:
    name: Security Checks
    runs-on: ubuntu-latest

    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: ${{ env.PYTHON_VERSION }}
          cache: 'pip'

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install bandit safety

      - name: Security check with Bandit
        run: bandit -r apps/ config/ -ll
        continue-on-error: true

      - name: Check dependencies with Safety
        run: safety check --json
        continue-on-error: true

      - name: Scan for secrets with TruffleHog
        uses: trufflesecurity/trufflehog@main
        with:
          path: ./
          base: ${{ github.event.repository.default_branch }}
          head: HEAD
```

#### 5.2 Workflow Déploiement Automatique

**Fichier** (`.github/workflows/deploy.yml`):
```yaml
name: Deploy

on:
  push:
    branches:
      - main        # Production
      - develop     # Staging

jobs:
  deploy:
    name: Deploy to ${{ github.ref == 'refs/heads/main' && 'Production' || 'Staging' }}
    runs-on: ubuntu-latest

    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Deploy to Render
        uses: johnbeynon/render-deploy-action@v0.0.8
        with:
          service-id: ${{ github.ref == 'refs/heads/main' && secrets.RENDER_SERVICE_ID_PROD || secrets.RENDER_SERVICE_ID_STAGING }}
          api-key: ${{ secrets.RENDER_API_KEY }}

      - name: Notify deployment
        if: always()
        run: |
          echo "Deployment to ${{ github.ref == 'refs/heads/main' && 'Production' || 'Staging' }} completed"
```

**GitHub Secrets à configurer**:
- `RENDER_API_KEY` - Clé API Render
- `RENDER_SERVICE_ID_PROD` - ID service production
- `RENDER_SERVICE_ID_STAGING` - ID service staging

---

### Phase 6: Environnements et Configuration

#### 6.1 Configurer django-environ

**Settings de base** (`config/settings/base.py`):
```python
import os
from pathlib import Path
import environ
import dj_database_url

# Build paths
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Environment variables
env = environ.Env(
    DEBUG=(bool, False),
    ALLOWED_HOSTS=(list, []),
    SECRET_KEY=(str, 'changeme'),
)

# Read .env file
environ.Env.read_env(os.path.join(BASE_DIR, '.env'))

# Security
SECRET_KEY = env('SECRET_KEY')
DEBUG = env('DEBUG')
ALLOWED_HOSTS = env('ALLOWED_HOSTS')

# Database
DATABASES = {
    'default': dj_database_url.config(
        default=env('DATABASE_URL', default='sqlite:///db.sqlite3'),
        conn_max_age=600,
        conn_health_checks=True,
    )
}

# Cache (Redis)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': env('REDIS_URL', default='redis://127.0.0.1:6379/0'),
    }
}

# Internationalization
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Europe/Paris'
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Media files
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default primary key
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
```

**Settings locaux** (`config/settings/local.py`):
```python
from .base import *

DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1', '0.0.0.0']

# Email backend console
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Development tools
INSTALLED_APPS += [
    'django_extensions',
    'debug_toolbar',
]

MIDDLEWARE += [
    'debug_toolbar.middleware.DebugToolbarMiddleware',
]

INTERNAL_IPS = ['127.0.0.1', 'localhost']

# CORS permissif en dev
CORS_ALLOW_ALL_ORIGINS = True

# Logging verbeux
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'DEBUG',
    },
}
```

**Settings production** (`config/settings/production.py`):
```python
from .base import *

DEBUG = False

# Security
SECURE_SSL_REDIRECT = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# HSTS
SECURE_HSTS_SECONDS = 31536000  # 1 an
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# CORS production
CORS_ALLOWED_ORIGINS = env('CORS_ALLOWED_ORIGINS', cast=list, default=[])

# Email
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = env('EMAIL_HOST', default='smtp.gmail.com')
EMAIL_PORT = env('EMAIL_PORT', cast=int, default=587)
EMAIL_USE_TLS = True
EMAIL_HOST_USER = env('EMAIL_HOST_USER', default='')
EMAIL_HOST_PASSWORD = env('EMAIL_HOST_PASSWORD', default='')
DEFAULT_FROM_EMAIL = env('DEFAULT_FROM_EMAIL', default='noreply@example.com')

# Logging production (JSON)
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'json': {
            '()': 'pythonjsonlogger.jsonlogger.JsonFormatter',
            'format': '%(asctime)s %(name)s %(levelname)s %(message)s'
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'json',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
    'loggers': {
        'django.request': {
            'handlers': ['console'],
            'level': 'WARNING',
            'propagate': False,
        },
    },
}

# Sentry
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration

if env('SENTRY_DSN', default=''):
    sentry_sdk.init(
        dsn=env('SENTRY_DSN'),
        integrations=[DjangoIntegration()],
        traces_sample_rate=0.1,
        send_default_pii=False,
        environment=env('ENVIRONMENT', default='production'),
    )
```

#### 6.2 Préparer configuration déploiement Render

**Fichier** (`render.yaml`):
```yaml
services:
  # Web service (Django)
  - type: web
    name: django-api
    runtime: python
    plan: starter
    region: frankfurt
    buildCommand: |
      pip install --upgrade pip
      pip install -r requirements/production.txt
      python manage.py collectstatic --noinput
      python manage.py migrate --noinput
    startCommand: gunicorn config.wsgi:application --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 120
    envVars:
      - key: DJANGO_SETTINGS_MODULE
        value: config.settings.production
      - key: PYTHON_VERSION
        value: 3.11.0
      - key: SECRET_KEY
        generateValue: true
      - key: DATABASE_URL
        fromDatabase:
          name: django-db
          property: connectionString
      - key: REDIS_URL
        fromService:
          type: redis
          name: django-cache
          property: connectionString
      - key: PORT
        value: 10000
    healthCheckPath: /api/health/
    autoDeploy: true

  # PostgreSQL
  - type: pserv
    name: django-db
    plan: starter
    region: frankfurt
    ipAllowList: []
    databaseName: django_prod
    databaseUser: django

  # Redis
  - type: redis
    name: django-cache
    plan: starter
    region: frankfurt
    ipAllowList: []
```

**Configuration Gunicorn** (`gunicorn_config.py`):
```python
"""Configuration Gunicorn pour production."""

import multiprocessing
import os

# Bind
bind = f"0.0.0.0:{os.getenv('PORT', '8000')}"

# Workers
workers = int(os.getenv('WEB_CONCURRENCY', multiprocessing.cpu_count() * 2 + 1))
worker_class = 'sync'
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 100

# Threads
threads = int(os.getenv('PYTHON_MAX_THREADS', '4'))

# Timeout
timeout = 120
keepalive = 5

# Logging
accesslog = '-'
errorlog = '-'
loglevel = 'info'
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s" %(D)s'

# Process naming
proc_name = 'django-api'

# Server mechanics
daemon = False
pidfile = None
user = None
group = None
tmp_upload_dir = None

# SSL
forwarded_allow_ips = '*'
```

---

### Phase 7: Déploiement Cloud (Render)

#### 7.1 Configuration compte Render

**Étapes**:

1. **Créer compte Render**
   - Aller sur https://render.com
   - S'inscrire avec GitHub
   - Autoriser accès au repository

2. **Configurer services depuis `render.yaml`**
   - Dashboard → New → Blueprint
   - Sélectionner repository
   - Render détecte `render.yaml` automatiquement
   - Review et créer services

3. **Définir variables d'environnement manuelles**
   - Dashboard → Service → Environment
   - Ajouter:
     ```
     SECRET_KEY=<généré automatiquement>
     ALLOWED_HOSTS=<nom-service>.onrender.com
     CORS_ALLOWED_ORIGINS=https://app.example.com
     SENTRY_DSN=<votre DSN Sentry>
     EMAIL_HOST_USER=<email>
     EMAIL_HOST_PASSWORD=<password>
     ```

#### 7.2 Premier déploiement

**Commandes post-déploiement** (via Shell Render):
```bash
# Créer superuser
python manage.py createsuperuser --email admin@example.com

# Vérifier migrations
python manage.py showmigrations

# Collecter statiques (si pas fait au build)
python manage.py collectstatic --noinput

# Vérifier configuration
python manage.py check --deploy
```

**Endpoints à tester**:
- `https://<service>.onrender.com/admin/` - Admin Django
- `https://<service>.onrender.com/api/` - API racine
- `https://<service>.onrender.com/api/docs/` - Documentation Swagger

#### 7.3 Configuration environnement Staging

**Créer service staging séparé**:
- Dupliquer configuration production
- Pointer vers branche `develop`
- URL: `https://<service>-staging.onrender.com`
- Base de données séparée

**Variables d'environnement staging**:
```env
ENVIRONMENT=staging
DEBUG=False
ALLOWED_HOSTS=<service>-staging.onrender.com
```

---

### Phase 8: Monitoring, Logs et Sécurité

#### 8.1 Intégrer Sentry

**Installation** (`requirements/production.txt`):
```txt
sentry-sdk[django]>=1.40
```

**Configuration** (déjà dans `config/settings/production.py`):
```python
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration
from sentry_sdk.integrations.logging import LoggingIntegration

sentry_logging = LoggingIntegration(
    level=logging.INFO,
    event_level=logging.ERROR
)

sentry_sdk.init(
    dsn=env('SENTRY_DSN'),
    integrations=[
        DjangoIntegration(),
        sentry_logging,
    ],
    traces_sample_rate=0.1,  # 10% des transactions
    profiles_sample_rate=0.1,  # 10% profiling
    send_default_pii=False,
    environment=env('ENVIRONMENT', default='production'),
    release=env('COMMIT_SHA', default='unknown'),
)
```

**Test Sentry**:
```python
# apps/core/views.py
from django.http import HttpResponse

def trigger_error(request):
    """Vue de test pour déclencher erreur Sentry."""
    division_by_zero = 1 / 0
```

#### 8.2 Configurer logs structurés

**Installation** (`requirements/production.txt`):
```txt
python-json-logger>=2.0
```

**Configuration logging JSON** (déjà dans production.py):
```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'json': {
            '()': 'pythonjsonlogger.jsonlogger.JsonFormatter',
            'format': '%(asctime)s %(name)s %(levelname)s %(message)s %(pathname)s %(lineno)d'
        },
        'simple': {
            'format': '{levelname} {asctime} {name} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'json',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
        'django.request': {
            'handlers': ['console'],
            'level': 'WARNING',
            'propagate': False,
        },
        'apps': {
            'handlers': ['console'],
            'level': 'DEBUG',
            'propagate': False,
        },
    },
}
```

**Utilisation dans le code**:
```python
import logging

logger = logging.getLogger(__name__)

def my_view(request):
    logger.info('User accessed endpoint', extra={
        'user_id': request.user.id,
        'ip_address': request.META.get('REMOTE_ADDR')
    })
```

#### 8.3 Checklist sécurité Django

**Audit de sécurité**:
```bash
python manage.py check --deploy
```

**Configuration sécurité production** (checklist):
```python
# config/settings/production.py

# ✅ SSL/HTTPS
SECURE_SSL_REDIRECT = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# ✅ Cookies sécurisés
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'
CSRF_COOKIE_SECURE = True
CSRF_COOKIE_HTTPONLY = True
CSRF_COOKIE_SAMESITE = 'Lax'

# ✅ Security headers
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# ✅ HSTS
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# ✅ CORS
CORS_ALLOWED_ORIGINS = env('CORS_ALLOWED_ORIGINS', cast=list)
CORS_ALLOW_CREDENTIALS = True

# ✅ Content Security Policy
CSP_DEFAULT_SRC = ("'self'",)
CSP_SCRIPT_SRC = ("'self'", "cdn.jsdelivr.net")
CSP_STYLE_SRC = ("'self'", "'unsafe-inline'")

# ✅ Allowed hosts strict
ALLOWED_HOSTS = env('ALLOWED_HOSTS', cast=list)

# ✅ Admin URL obfuscation
ADMIN_URL = env('ADMIN_URL', default='admin/')
```

**Fichier `requirements/production.txt`**:
```txt
-r base.txt

# Production server
gunicorn>=21.2

# Monitoring
sentry-sdk[django]>=1.40
python-json-logger>=2.0

# Security
django-csp>=3.8

# Performance
django-redis>=5.4
```

---

### Phase 9: Gestion des Migrations en Production

#### 9.1 Workflow migrations sécurisé

**Checklist avant migration production**:

1. **Développement local**:
```bash
# Créer migration
python manage.py makemigrations

# Vérifier SQL généré
python manage.py sqlmigrate app_name migration_number

# Tester migration
python manage.py migrate

# Vérifier rollback possible
python manage.py migrate app_name previous_migration
python manage.py migrate app_name latest_migration
```

2. **Staging**:
```bash
# Voir plan de migration
python manage.py migrate --plan

# Appliquer
python manage.py migrate

# Tester application
# ...

# Valider données
python manage.py shell
```

3. **Production** (via Render Shell ou automatique):
```bash
# Backup DB (automatique sur Render)
# Render fait des backups quotidiens automatiquement

# Migration
python manage.py migrate --noinput

# Vérifier
python manage.py showmigrations
```

#### 9.2 Migrations safe vs risquées

**✅ Safe migrations** (peuvent tourner avec 0 downtime):
```python
# Ajout colonne avec default
migrations.AddField(
    model_name='user',
    name='email_verified',
    field=models.BooleanField(default=False),
)

# Ajout colonne nullable
migrations.AddField(
    model_name='user',
    name='phone',
    field=models.CharField(max_length=20, null=True, blank=True),
)

# Ajout index (avec concurrent sur PostgreSQL)
migrations.AddIndex(
    model_name='product',
    index=models.Index(fields=['created_at'], name='product_created_idx'),
)
```

**❌ Migrations risquées** (nécessitent attention):
```python
# NOT NULL sans default (échoue si données existantes)
migrations.AddField(
    model_name='user',
    name='phone',
    field=models.CharField(max_length=20),  # ❌ Pas de default
)

# ALTER colonne (peut être lent sur grosse table)
migrations.AlterField(
    model_name='product',
    name='description',
    field=models.TextField(),  # Si avant CharField, peut prendre du temps
)

# DROP colonne avec données
migrations.RemoveField(
    model_name='user',
    name='old_field',  # ❌ Perte de données
)
```

**Stratégie 3-steps pour migrations complexes**:

Exemple: Renommer colonne `old_name` → `new_name`

**Migration 1** - Ajouter nouvelle colonne:
```python
migrations.AddField(
    model_name='user',
    name='new_name',
    field=models.CharField(max_length=100, null=True),
)
```

**Migration 2** - Copier données:
```python
def copy_data(apps, schema_editor):
    User = apps.get_model('users', 'User')
    User.objects.update(new_name=F('old_name'))

migrations.RunPython(copy_data, reverse_code=migrations.RunPython.noop)
```

**Migration 3** - Supprimer ancienne colonne (après validation):
```python
migrations.RemoveField(
    model_name='user',
    name='old_name',
)
```

---

### Phase 10: Documentation et Processus Équipe

#### 10.1 README.md

**Contenu** (`README.md`):
```markdown
# Nom du Projet Django

Description courte du projet.

## 🚀 Quick Start

### Prérequis

- Python 3.11+
- Docker & Docker Compose
- Git

### Installation locale

1. **Cloner le repository**
   ```bash
   git clone <url>
   cd pipeline
   ```

2. **Créer environnement virtuel**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```

3. **Installer dépendances**
   ```bash
   pip install -r requirements/local.txt
   ```

4. **Configuration environnement**
   ```bash
   cp .env.example .env
   # Éditer .env avec vos valeurs
   ```

5. **Lancer avec Docker**
   ```bash
   docker-compose up --build
   ```

6. **Appliquer migrations**
   ```bash
   docker-compose exec web python manage.py migrate
   docker-compose exec web python manage.py createsuperuser
   ```

7. **Accéder à l'application**
   - API: http://localhost:8000/api/
   - Admin: http://localhost:8000/admin/
   - Docs: http://localhost:8000/api/docs/

## 🧪 Tests

```bash
# Lancer tous les tests
pytest

# Avec couverture
pytest --cov

# Tests spécifiques
pytest tests/test_users.py

# Tests parallèles
pytest -n auto
```

## 🔧 Commandes utiles

```bash
# Formater le code
ruff format apps/ config/

# Linter
ruff check apps/ config/

# Créer migration
python manage.py makemigrations

# Shell Django
python manage.py shell_plus

# Créer app
python manage.py startapp nom_app apps/nom_app
```

## 📁 Structure du Projet

```
pipeline/
├── apps/               # Applications Django
├── config/             # Configuration Django
│   └── settings/       # Settings par environnement
├── tests/              # Tests
├── requirements/       # Dependencies
├── .github/workflows/  # CI/CD
└── docker-compose.yml  # Dev environment
```

## 🚢 Déploiement

- **Staging**: Auto-deploy sur push vers `develop`
- **Production**: Auto-deploy sur push vers `main`

URL:
- Production: https://api.example.com
- Staging: https://api-staging.example.com

## 📚 Documentation

- [Contributing Guide](CONTRIBUTING.md)
- [API Documentation](https://api.example.com/docs/)

## 📝 License

MIT
```

#### 10.2 CONTRIBUTING.md

**Contenu** (`CONTRIBUTING.md`):
```markdown
# Guide de Contribution

## Workflow Git

### Branches

- `main` - Production (protégée)
- `develop` - Staging (protégée)
- `feature/*` - Nouvelles fonctionnalités
- `bugfix/*` - Corrections de bugs
- `hotfix/*` - Corrections urgentes production

### Process de développement

1. **Créer une branche depuis `develop`**
   ```bash
   git checkout develop
   git pull origin develop
   git checkout -b feature/nom-fonctionnalite
   ```

2. **Développer et committer**
   ```bash
   git add .
   git commit -m "feat: description de la fonctionnalité"
   ```

3. **Pousser et créer Pull Request**
   ```bash
   git push origin feature/nom-fonctionnalite
   ```

4. **Code Review**
   - Minimum 1 approbation requise
   - Tests CI doivent passer
   - Pas de conflits

5. **Merge dans `develop`**
   - Squash commits si nécessaire
   - Delete branch après merge

### Convention de Commits (Conventional Commits)

Format: `type(scope): description`

Types:
- `feat`: Nouvelle fonctionnalité
- `fix`: Correction de bug
- `docs`: Documentation
- `style`: Formatage, missing semi colons, etc.
- `refactor`: Refactoring de code
- `test`: Ajout de tests
- `chore`: Maintenance, dependencies

Exemples:
```
feat(users): add email verification
fix(api): correct pagination bug
docs(readme): update installation steps
test(users): add registration tests
```

## Standards de Code

### Python

- **Formatage**: Black (88 caractères)
- **Imports**: isort (profil black)
- **Linting**: Ruff
- **Type hints**: Encouragés, vérifiés avec mypy

### Pre-commit Hooks

Installer:
```bash
pre-commit install
```

Les hooks valident automatiquement:
- Formatage Black
- Tri imports
- Ruff linting
- Trailing whitespace
- Fichiers trop larges

### Tests

- **Couverture minimale**: 80%
- **Tests obligatoires** pour:
  - Nouveaux endpoints API
  - Nouveaux modèles
  - Modifications de logique métier

Lancer tests:
```bash
pytest --cov
```

## Code Review Checklist

### Pour l'auteur

- [ ] Tests ajoutés et passent
- [ ] Documentation mise à jour
- [ ] Pas de prints/debugger laissés
- [ ] Migrations créées si nécessaire
- [ ] Pre-commit hooks passent

### Pour le reviewer

- [ ] Logique correcte et claire
- [ ] Tests appropriés
- [ ] Pas de code dupliqué
- [ ] Sécurité vérifiée (pas de secrets)
- [ ] Performance acceptable

## Database Migrations

### Créer migration

```bash
python manage.py makemigrations
python manage.py migrate
```

### Guidelines

- ✅ Toujours tester localement
- ✅ Donner noms explicites aux migrations
- ✅ Vérifier SQL généré avec `sqlmigrate`
- ⚠️ Éviter changements destructifs
- ⚠️ Utiliser `null=True` ou `default` pour nouveaux champs

## Questions ?

Ouvrir une issue ou contacter l'équipe.
```

#### 10.3 Documentation API (DRF Spectacular)

**Installation** (`requirements/base.txt`):
```txt
drf-spectacular>=0.27
```

**Configuration** (`config/settings/base.py`):
```python
INSTALLED_APPS += [
    'drf_spectacular',
]

REST_FRAMEWORK = {
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

SPECTACULAR_SETTINGS = {
    'TITLE': 'Django API',
    'DESCRIPTION': 'API REST pour [Nom du Projet]',
    'VERSION': '1.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
    'COMPONENT_SPLIT_REQUEST': True,
}
```

**URLs** (`config/urls.py`):
```python
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

urlpatterns = [
    # API Schema
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # Swagger UI
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),

    # ReDoc
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
```

**Documenter vos vues**:
```python
from drf_spectacular.utils import extend_schema, OpenApiParameter
from rest_framework import viewsets

class UserViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les utilisateurs.
    """

    @extend_schema(
        summary="Liste des utilisateurs",
        description="Récupère la liste paginée de tous les utilisateurs.",
        parameters=[
            OpenApiParameter(
                name='search',
                description='Recherche par email ou nom',
                required=False,
                type=str
            ),
        ],
        responses={200: UserSerializer(many=True)},
    )
    def list(self, request):
        pass
```

---

## Structure du Projet

### Arborescence Complète

```
pipeline/
│
├── .github/
│   └── workflows/
│       ├── ci.yml                    # Tests & linting
│       └── deploy.yml                # Déploiement auto
│
├── apps/
│   ├── __init__.py
│   ├── users/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   ├── tests.py
│   │   └── migrations/
│   └── core/
│       ├── __init__.py
│       ├── models.py                 # Modèles abstraits
│       ├── middleware.py
│       ├── utils.py
│       └── management/
│           └── commands/
│
├── config/
│   ├── __init__.py
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py                   # Settings communs
│   │   ├── local.py                  # Développement
│   │   └── production.py             # Production
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                   # Fixtures pytest
│   ├── factories.py                  # Factory Boy
│   ├── test_users.py
│   └── integration/
│       └── test_api.py
│
├── requirements/
│   ├── base.txt                      # Production minimale
│   ├── local.txt                     # Dev (inclut base)
│   └── production.txt                # Prod (inclut base)
│
├── staticfiles/                      # Générés par collectstatic
├── media/                            # Uploads utilisateurs
│
├── .env.example                      # Template environnement
├── .gitignore
├── .pre-commit-config.yaml
├── docker-compose.yml
├── Dockerfile
├── .dockerignore
├── gunicorn_config.py
├── manage.py
├── pytest.ini
├── pyproject.toml                    # Config Black, Ruff, isort, mypy
├── render.yaml                       # Config déploiement Render
├── README.md
├── CONTRIBUTING.md
└── PIPELINE_DJANGO.md                # Ce fichier
```

---

## Stack Technologique

### Backend

| Composant | Technologie | Version | Usage |
|-----------|-------------|---------|-------|
| Framework | Django | 5.0+ | Framework web Python |
| API | Django REST Framework | 3.14+ | API REST |
| Authentification | djangorestframework-simplejwt | 5.3+ | JWT tokens |
| Base de données | PostgreSQL | 15+ | Base principale |
| Cache | Redis | 7+ | Cache, sessions |
| Server (prod) | Gunicorn | 21+ | WSGI server |

### Outils de Développement

| Outil | Usage |
|-------|-------|
| Ruff | Linting rapide (remplace flake8) |
| Black | Formatage automatique |
| isort | Tri des imports |
| mypy | Vérification de types |
| pytest-django | Framework de tests |
| factory-boy | Factories pour tests |
| pre-commit | Git hooks |

### DevOps & Infrastructure

| Service | Usage |
|---------|-------|
| Docker | Containerisation dev |
| GitHub Actions | CI/CD |
| Render | Hébergement production |
| PostgreSQL (Render) | Base de données managée |
| Redis (Render) | Cache managé |
| Sentry | Monitoring erreurs |
| Codecov | Couverture de tests |

### Bibliothèques Utilitaires

| Package | Usage |
|---------|-------|
| django-environ | Variables d'environnement |
| dj-database-url | Configuration DB via URL |
| django-cors-headers | CORS pour API |
| django-filter | Filtrage endpoints |
| drf-spectacular | Documentation OpenAPI/Swagger |
| python-json-logger | Logs structurés JSON |

---

## Vérifications par Phase

### Phase 1-2: Setup Initial

**Checklist**:
- [ ] `python manage.py runserver` démarre sans erreur
- [ ] `docker-compose up` lance Django + PostgreSQL + Redis
- [ ] `.env` configuré et fonctionnel
- [ ] Pre-commit hooks installés et fonctionnent
- [ ] `black --check apps/` passe
- [ ] `ruff check apps/` passe sans erreur

**Commandes de vérification**:
```bash
python manage.py check
docker-compose ps
pre-commit run --all-files
```

### Phase 3: Tests

**Checklist**:
- [ ] `pytest` passe tous les tests
- [ ] Couverture >= 80% (`pytest --cov`)
- [ ] Tests API fonctionnent avec client DRF
- [ ] Factories créées pour modèles principaux
- [ ] Tests unitaires et d'intégration séparés

**Commandes**:
```bash
pytest --cov --cov-report=html
pytest -v --tb=short
pytest -m "not slow"
```

### Phase 5: CI/CD

**Checklist**:
- [ ] GitHub Actions workflow créé
- [ ] Tests passent dans CI
- [ ] Linting passe dans CI
- [ ] Coverage uploadé sur Codecov
- [ ] Aucun secret exposé (TruffleHog clean)
- [ ] Badge CI dans README

**Vérification**:
- Voir: https://github.com/<user>/<repo>/actions
- Badge: `![CI](https://github.com/<user>/<repo>/workflows/CI/badge.svg)`

### Phase 7: Déploiement

**Checklist**:
- [ ] Application accessible via HTTPS
- [ ] Admin Django fonctionnel (`/admin/`)
- [ ] API retourne données (`/api/`)
- [ ] Documentation Swagger visible (`/api/docs/`)
- [ ] Migrations appliquées
- [ ] Collectstatic exécuté
- [ ] CORS configuré correctement

**Endpoints à tester**:
```bash
curl https://<service>.onrender.com/api/
curl https://<service>.onrender.com/api/docs/
curl https://<service>.onrender.com/admin/
```

### Phase 8: Production

**Checklist**:
- [ ] Erreurs remontées dans Sentry
- [ ] Logs visibles dans dashboard Render
- [ ] `python manage.py check --deploy` sans warnings
- [ ] HTTPS forcé (redirect HTTP → HTTPS)
- [ ] Cookies sécurisés
- [ ] HSTS actif
- [ ] Secrets stockés dans variables Render

**Commandes de vérification**:
```bash
python manage.py check --deploy
curl -I https://<service>.onrender.com
```

### Phase 9: Migrations

**Checklist**:
- [ ] Migrations testées localement
- [ ] Migrations testées en staging
- [ ] Plan de rollback documenté
- [ ] Backup DB avant migration prod
- [ ] Migrations backward-compatible
- [ ] Aucune perte de données

**Commandes**:
```bash
python manage.py migrate --plan
python manage.py showmigrations
python manage.py sqlmigrate app_name migration_number
```

---

## Décisions Architecturales

### 1. Plateforme de Déploiement: Render

**Choix**: Render (au lieu de Heroku, Railway, Fly.io)

**Justification**:
- ✅ PostgreSQL gratuit (jusqu'à 1GB)
- ✅ Preview environments automatiques pour PR
- ✅ Documentation excellente et claire
- ✅ UI intuitive
- ✅ Support natif Django
- ✅ Auto-deploy depuis GitHub
- ✅ Backups automatiques base de données
- ✅ Région EU disponible (Frankfurt)

**Alternatives**:
- **Railway**: Bon pricing per-usage, mais moins de features
- **Fly.io**: Ultra performant, mais courbe apprentissage
- **Heroku**: Fiable mais cher ($7/mois minimum)

### 2. Base de Données: PostgreSQL dès le début

**Choix**: PostgreSQL 15+ même en développement local (via Docker)

**Justification**:
- ✅ Cohérence dev/prod (pas de surprises SQLite → PostgreSQL)
- ✅ Features PostgreSQL disponibles (JSON fields, full-text search, etc.)
- ✅ Tests de migrations réalistes
- ✅ Performance queries similaire
- ❌ Légèrement plus complexe setup initial (mitigé par Docker)

### 3. CI/CD: GitHub Actions

**Choix**: GitHub Actions (au lieu de GitLab CI, CircleCI, Travis)

**Justification**:
- ✅ Gratuit pour repos publics
- ✅ 2000 minutes/mois pour repos privés
- ✅ Intégration native GitHub
- ✅ Marketplace d'actions riche
- ✅ Matrix builds (Python 3.11, 3.12)
- ✅ Services Docker (PostgreSQL, Redis)

### 4. Linting: Ruff au lieu de Flake8

**Choix**: Ruff (linter moderne en Rust)

**Justification**:
- ✅ **10-100x plus rapide** que flake8
- ✅ Superset de flake8, isort, pyupgrade
- ✅ Règles Django natives (DJ)
- ✅ Configuration unique (`pyproject.toml`)
- ✅ Adoption croissante (2024-2026)
- ✅ Auto-fix intégré

### 5. Tests: pytest-django au lieu de unittest

**Choix**: pytest-django

**Justification**:
- ✅ Fixtures puissantes et réutilisables
- ✅ Assertions plus claires
- ✅ Meilleure découverte de tests
- ✅ Plugins riches (pytest-cov, pytest-xdist)
- ✅ Tests parallèles (`-n auto`)
- ✅ Standard de l'industrie Python

### 6. Stratégie Git: Git Flow Simplifié

**Choix**: Branches main (prod), develop (staging), feature/* (dev)

**Justification**:
- ✅ Simple pour petite équipe (3-5 personnes)
- ✅ Staging dédié pour validation
- ✅ Auto-deploy clair (develop → staging, main → prod)
- ❌ Pas trunk-based (trop risqué pour MVP)
- ❌ Pas full Git Flow (trop complexe pour petite équipe)

### 7. Authentification API: JWT

**Choix**: djangorestframework-simplejwt

**Justification**:
- ✅ Stateless (scalable)
- ✅ Standard pour API REST
- ✅ Compatible avec frontends JS (React, Vue)
- ✅ Mobile-friendly
- ✅ Refresh tokens intégrés
- ❌ Plus complexe que session auth (acceptable pour API)

### 8. Gestion Secrets: Variables d'Environnement

**Choix**: `.env` local + GitHub Secrets (CI) + Render Environment Variables (prod)

**Justification**:
- ✅ 12-factor app compliance
- ✅ Pas de secrets dans Git
- ✅ Facile à changer par environnement
- ✅ Standard industrie
- ❌ Pas de secret rotation automatique (acceptable pour MVP)

---

## Guides de Configuration

### Configuration Initiale Projet

**1. Créer environnement virtuel**:
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

**2. Installer Django et initialiser projet**:
```bash
pip install Django
django-admin startproject config .
```

**3. Réorganiser structure**:
```bash
mkdir -p config/settings
mv config/settings.py config/settings/base.py
mkdir apps requirements tests
touch apps/__init__.py
```

**4. Créer fichiers requirements**:

`requirements/base.txt`:
```txt
Django>=5.0,<5.1
djangorestframework>=3.14,<4.0
djangorestframework-simplejwt>=5.3
django-filter>=23.5
django-cors-headers>=4.3
django-environ>=0.11
dj-database-url>=2.1
psycopg2-binary>=2.9
redis>=5.0
hiredis>=2.3
```

`requirements/local.txt`:
```txt
-r base.txt

# Dev tools
django-extensions>=3.2
django-debug-toolbar>=4.2

# Code quality
ruff>=0.3.0
black>=24.0
isort>=5.13
mypy>=1.8
django-stubs>=4.2
djangorestframework-stubs>=3.14

# Tests
pytest>=8.0
pytest-django>=4.7
pytest-cov>=4.1
pytest-xdist>=3.5
factory-boy>=3.3
faker>=22.0

# Pre-commit
pre-commit>=3.6
```

`requirements/production.txt`:
```txt
-r base.txt

# Production server
gunicorn>=21.2

# Monitoring
sentry-sdk[django]>=1.40
python-json-logger>=2.0

# Performance
django-redis>=5.4

# Security
django-csp>=3.8

# API docs
drf-spectacular>=0.27
```

**5. Installer et configurer pre-commit**:
```bash
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

### Configuration Render

**1. Créer `render.yaml` à la racine**:
Voir section [Phase 6.2](#62-préparer-configuration-déploiement-render)

**2. Pousser sur GitHub**:
```bash
git add .
git commit -m "feat: add Render configuration"
git push origin main
```

**3. Dans Render Dashboard**:
- New → Blueprint
- Connecter repository GitHub
- Render détecte `render.yaml`
- Review et Create

**4. Configurer variables d'environnement**:
- Dashboard → Service → Environment
- Ajouter variables manquantes (SENTRY_DSN, EMAIL, etc.)

**5. Trigger premier build**:
- Dashboard → Manual Deploy → Deploy latest commit

### Configuration Sentry

**1. Créer compte Sentry**:
- Aller sur https://sentry.io
- Créer organisation et projet Django

**2. Récupérer DSN**:
- Settings → Projects → [Votre Projet] → Client Keys (DSN)
- Copier DSN

**3. Ajouter à variables d'environnement**:
```env
# Local (.env)
SENTRY_DSN=https://xxx@xxx.ingest.sentry.io/xxx

# Production (Render Environment Variables)
SENTRY_DSN=https://xxx@xxx.ingest.sentry.io/xxx
ENVIRONMENT=production
```

**4. Tester**:
Créer vue de test (à supprimer après):
```python
# apps/core/views.py
def trigger_sentry_error(request):
    division_by_zero = 1 / 0
```

Accéder à `/sentry-test/` → Erreur doit apparaître dans Sentry

### Configuration GitHub Actions

**1. Créer secrets GitHub**:
- Repository → Settings → Secrets and variables → Actions
- New repository secret:
  - `RENDER_API_KEY`
  - `RENDER_SERVICE_ID_PROD`
  - `RENDER_SERVICE_ID_STAGING`

**2. Créer workflows**:
Voir sections [Phase 5.1](#51-workflow-github-actions---tests-et-linting) et [Phase 5.2](#52-workflow-déploiement-automatique)

**3. Protéger branches**:
- Repository → Settings → Branches
- Branch protection rules:
  - Branch name pattern: `main`
  - ✅ Require pull request before merging
  - ✅ Require status checks to pass (CI)
  - ✅ Require branches to be up to date

Répéter pour `develop`

---

## Considérations Futures (Post-MVP)

### Scalabilité

**Migration vers Kubernetes** (si croissance forte):
- **Quand**: Trafic > 10k utilisateurs, besoin auto-scaling avancé
- **Plateformes**: GKE (Google), EKS (AWS), AKS (Azure)
- **Outils**: Helm charts, kubectl, Terraform
- **Coût**: Plus élevé, nécessite expertise DevOps

**Auto-scaling horizontal**:
- Render propose auto-scaling (plan Business)
- Kubernetes: Horizontal Pod Autoscaler (HPA)

### Tâches Asynchrones

**Celery + Redis/RabbitMQ**:
- **Cas d'usage**: Emails, traitement de fichiers, exports, jobs planifiés
- **Installation**:
  ```bash
  pip install celery[redis]
  ```
- **Configuration**:
  ```python
  # config/celery.py
  from celery import Celery

  app = Celery('config')
  app.config_from_object('django.conf:settings', namespace='CELERY')
  app.autodiscover_tasks()
  ```
- **Worker**: `celery -A config worker -l info`

### CDN pour Fichiers Statiques

**CloudFlare / AWS CloudFront / Bunny CDN**:
- **Objectif**: Performance globale, réduire charge serveur
- **Setup Django**:
  ```python
  # config/settings/production.py
  STATIC_URL = 'https://cdn.example.com/static/'
  MEDIA_URL = 'https://cdn.example.com/media/'
  ```
- **Coût**: CloudFlare gratuit, CloudFront pay-per-use

### Object Storage

**AWS S3 / Google Cloud Storage / Backblaze B2**:
- **Cas d'usage**: Images, vidéos, documents uploadés
- **Installation**:
  ```bash
  pip install django-storages boto3
  ```
- **Configuration**:
  ```python
  DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
  AWS_STORAGE_BUCKET_NAME = 'mybucket'
  AWS_S3_REGION_NAME = 'eu-west-1'
  ```

### Monitoring Avancé

**DataDog / New Relic**:
- **Features**: APM (Application Performance Monitoring), traces, profiling
- **Cas d'usage**: Optimisation performance, détection bottlenecks
- **Coût**: $15-100/mois selon plan
- **Alternative gratuite**: Django Debug Toolbar (dev uniquement)

### Feature Flags

**LaunchDarkly / django-waffle**:
- **Objectif**: Déploiements progressifs, A/B testing, kill switches
- **Installation** (django-waffle):
  ```bash
  pip install django-waffle
  ```
- **Usage**:
  ```python
  from waffle import flag_is_active

  if flag_is_active(request, 'new_feature'):
      # Nouvelle fonctionnalité
  else:
      # Ancienne version
  ```

### Websockets Temps Réel

**Django Channels + Redis**:
- **Cas d'usage**: Chat, notifications live, tableaux de bord temps réel
- **Installation**:
  ```bash
  pip install channels channels-redis
  ```
- **Configuration**:
  ```python
  INSTALLED_APPS += ['channels']
  ASGI_APPLICATION = 'config.asgi.application'
  ```

### Multi-tenancy

**django-tenant-schemas / django-tenants**:
- **Cas d'usage**: SaaS avec isolation données par client
- **Approche**: Schema PostgreSQL par tenant
- **Complexité**: Élevée, nécessaire seulement si SaaS B2B

### GraphQL

**Graphene-Django**:
- **Cas d'usage**: Alternative à REST, meilleure flexibilité frontend
- **Installation**:
  ```bash
  pip install graphene-django
  ```
- **Quand**: Frontend complexe avec besoins données variables

### Internationalisation (i18n)

**Django i18n intégré**:
- **Activation**:
  ```python
  LANGUAGE_CODE = 'fr-fr'
  LANGUAGES = [
      ('fr', 'Français'),
      ('en', 'English'),
  ]
  USE_I18N = True
  LOCALE_PATHS = [BASE_DIR / 'locale']
  ```
- **Commandes**:
  ```bash
  python manage.py makemessages -l en
  python manage.py compilemessages
  ```

---

## Ressources et Références

### Documentation Officielle

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [PostgreSQL](https://www.postgresql.org/docs/)
- [Render Docs](https://render.com/docs)
- [GitHub Actions](https://docs.github.com/en/actions)

### Outils et Bibliothèques

- [Ruff](https://github.com/astral-sh/ruff)
- [Black](https://black.readthedocs.io/)
- [pytest-django](https://pytest-django.readthedocs.io/)
- [Sentry](https://docs.sentry.io/platforms/python/guides/django/)
- [drf-spectacular](https://drf-spectacular.readthedocs.io/)

### Best Practices

- [Django Best Practices](https://django-best-practices.readthedocs.io/)
- [12-Factor App](https://12factor.net/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Semantic Versioning](https://semver.org/)

### Communauté

- [Django Forum](https://forum.djangoproject.com/)
- [Django Discord](https://discord.gg/django)
- [r/django](https://www.reddit.com/r/django/)
- [Stack Overflow - Django](https://stackoverflow.com/questions/tagged/django)

---

## Conclusion

Ce pipeline Django complet couvre toute la chaîne de production, de l'initialisation du projet jusqu'à la mise en service pour le client. L'approche privilégie:

1. **Simplicité** - Cloud managé (Render), outils modernes (Ruff, pytest)
2. **Automatisation** - CI/CD GitHub Actions, pre-commit hooks, auto-deploy
3. **Qualité** - Tests 80%+, linting, type checking, code reviews
4. **Sécurité** - HTTPS, secrets management, audit Django, Sentry
5. **Scalabilité** - Architecture modulaire, PostgreSQL, Redis, migration path vers Kubernetes

Le pipeline est conçu pour une **petite équipe (3-5 développeurs)** travaillant sur un **MVP avec API REST**, avec possibilité d'évoluer selon les besoins futurs.

---

**Version**: 1.0  
**Dernière mise à jour**: 5 mars 2026
