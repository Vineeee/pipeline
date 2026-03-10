# Pipeline Django - Projet MVP

Application Django avec API REST - Pipeline de développement complet.

## 📋 Prérequis

⚠️ **Python 3.11+ doit être installé sur votre système.**

### Installation de Python

1. Téléchargez Python 3.11 ou supérieur depuis https://www.python.org/downloads/
2. **Important**: Cochez "Add Python to PATH" pendant l'installation
3. Vérifiez l'installation:
   ```cmd
   python --version
   ```

## 🚀 Installation

### 1. Créer et activer l'environnement virtuel

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 2. Installer les dépendances

```cmd
pip install --upgrade pip
pip install -r requirements\local.txt
```

### 3. Configurer les variables d'environnement

```cmd
copy .env.example .env
```

Éditez le fichier `.env` et modifiez les valeurs selon vos besoins.

### 4. Appliquer les migrations

```cmd
python manage.py migrate
```

### 5. Créer un superutilisateur

```cmd
python manage.py createsuperuser
```

### 6. Lancer le serveur de développement

```cmd
python manage.py runserver
```

Accédez à:
- Application: http://localhost:8000/
- Admin: http://localhost:8000/admin/
- API Docs: http://localhost:8000/api/docs/

## 📁 Structure du Projet

```
pipeline/
├── apps/                      # Applications Django
├── config/                    # Configuration
│   ├── settings/  
│   │   ├── base.py           # Settings communs
│   │   ├── local.py          # Développement
│   │   └── production.py     # Production
│   ├── urls.py               # URLs principales
│   ├── wsgi.py               # WSGI
│   └── asgi.py               # ASGI
├── tests/                     # Tests
├── requirements/              # Dépendances
│   ├── base.txt              # Production
│   ├── local.txt             # Développement
│   └── production.txt        # Production complète
├── .env.example              # Template environnement
├── .gitignore                # Git ignore
├── manage.py                 # Django CLI
└── PIPELINE_DJANGO.md        # Documentation complète
```

## 🔧 Commandes utiles

```cmd
# Créer migration
python manage.py makemigrations

# Appliquer migrations
python manage.py migrate

# Shell Django
python manage.py shell

# Collecter fichiers statiques
python manage.py collectstatic

# Lancer tous les tests
pytest

# Tests avec coverage
pytest --cov=apps --cov-report=html

# Tests spécifiques
pytest tests/test_models.py
pytest tests/test_api_users.py -v

# Formater le code
ruff format apps\ config\ tests\

# Linter
ruff check apps\ config\ tests\

# Hook pre-commit
pre-commit install
pre-commit run --all-files
```

## ✅ Phases complétées

- ✅ **Phase 1**: Structure projet Django + DRF + Git
- ✅ **Phase 2**: Qualité de code (Ruff: linting + formatage + imports, mypy, pre-commit)
- ✅ **Phase 3**: Tests automatisés + App Users
  - 41+ tests (pytest-django, Factory Boy)
  - Modèle User personnalisé (authentification par email)
  - API REST complète avec JWT
  - Voir [PHASE3_TESTS.md](PHASE3_TESTS.md) pour les détails
- ✅ **Phase 4**: Configuration locale sans Docker
  - SQLite en développement (léger et simple)
  - Scripts d'installation automatique (Windows + Linux/macOS)
  - PostgreSQL optionnel pour dev
  - Voir [PHASE4_SETUP.md](PHASE4_SETUP.md) pour les détails- ✅ **Phase 5**: CI/CD avec GitHub Actions
  - Workflow CI : Tests, linting, sécurité
  - Workflow Deploy : Déploiement automatique Render
  - Matrix tests Python 3.11 + 3.12
  - Services PostgreSQL + Redis dans le cloud
  - Voir [PHASE5_CICD.md](PHASE5_CICD.md) pour les détails
## 📚 Documentation Complète

Consultez [PIPELINE_DJANGO.md](PIPELINE_DJANGO.md) pour:
- Plan complet des 10 phases d'implémentation
- Guide de configuration Docker
- Configuration CI/CD avec GitHub Actions
- Déploiement sur Render
- Tests automatisés
- Monitoring et sécurité

## 🐛 Résolution de problèmes

### Python non trouvé

Si `python` ne fonctionne pas, essayez:
```cmd
py -m venv .venv
```

### Problèmes d'installation de psycopg2

Si l'installation de `psycopg2-binary` échoue, installez les Visual C++ Build Tools:
https://visualstudio.microsoft.com/visual-cpp-build-tools/

## 📝 Prochaines étapes

Voir [PIPELINE_DJANGO.md](PIPELINE_DJANGO.md) pour continuer avec:
- ✅ Phase 1: Structure projet + DRF - **TERMINÉ**
- ✅ Phase 2: Qualité de code (Black, Ruff, pre-commit) - **TERMINÉ**
- ✅ Phase 3: Tests automatisés (pytest, Factory Boy) - **TERMINÉ**
- ✅ Phase 4: Configuration locale sans Docker - **TERMINÉ**
- ✅ Phase 5: CI/CD (GitHub Actions) - **TERMINÉ**
- ⏭️ Phase 6: Configuration environnements (django-environ) - **SUIVANT**
- Phase 7: Déploiement (Render)
- Phase 8: Monitoring & logs (Sentry)
- Phases 9-10: Migrations, documentation

## 🚀 Démarrage Rapide

**Installation automatique (recommandé)** :
```cmd
scripts\setup_local.bat
```

Puis :
```cmd
python manage.py createsuperuser
python manage.py runserver
```

Voir [PHASE4_SETUP.md](PHASE4_SETUP.md) pour plus de détails.

## 📄 License

MIT
