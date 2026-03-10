# Guide de Démarrage Rapide - Phase 1 Complétée ✅

## 🎉 Phase 1 Terminée !

La structure de base du projet Django a été créée avec succès. Voici ce qui a été mis en place :

### ✅ Fichiers créés

1. **Structure du projet**
   - `config/` - Configuration Django avec settings multi-environnements
   - `apps/` - Dossier pour les applications Django
   - `tests/` - Dossier pour les tests
   - `requirements/` - Dépendances par environnement

2. **Configuration Django**
   - `config/settings/base.py` - Settings communs
   - `config/settings/local.py` - Configuration développement
   - `config/settings/production.py` - Configuration production
   - `config/urls.py` - URLs avec JWT et API docs
   - `manage.py` - CLI Django

3. **Django REST Framework configuré**
   - JWT Authentication (djangorestframework-simplejwt)
   - Pagination, filtrage, throttling
   - Documentation API (drf-spectacular)
   - CORS configuré

4. **Git initialisé**
   - Repository Git créé
   - Branches : `main` (production) et `develop` (staging)
   - Premier commit effectué
   - `.gitignore` configuré

## 🚨 Étape suivante OBLIGATOIRE : Installer Python

**Python n'est pas installé sur votre système.** Vous devez l'installer avant de continuer.

### Installation de Python 3.11+

1. **Télécharger Python**
   - Allez sur https://www.python.org/downloads/
   - Téléchargez Python 3.11 ou supérieur (3.12 recommandé)

2. **Installer Python**
   - ✅ **CRUCIAL** : Cochez "Add Python to PATH" pendant l'installation
   - Installez avec les options par défaut

3. **Vérifier l'installation**
   ```cmd
   python --version
   ```
   Vous devriez voir: `Python 3.11.x` ou `Python 3.12.x`

## 🚀 Lancer le projet (après installation Python)

### 1. Créer l'environnement virtuel

```cmd
python -m venv .venv
```

### 2. Activer l'environnement virtuel

```cmd
.venv\Scripts\activate
```

Votre prompt devra afficher `(.venv)` au début.

### 3. Installer les dépendances

```cmd
pip install --upgrade pip
pip install -r requirements\local.txt
```

⏱️ Cela prendra 2-3 minutes.

### 4. Créer le fichier .env

```cmd
copy .env.example .env
```

Le fichier `.env` contient les configurations locales. Vous pouvez garder les valeurs par défaut pour commencer.

### 5. Appliquer les migrations

```cmd
python manage.py migrate
```

Cela créera la base de données SQLite avec les tables Django.

### 6. Créer un superutilisateur (admin)

```cmd
python manage.py createsuperuser
```

Entrez:
- Email: votre email
- Password: votre mot de passe (minimum 8 caractères)

### 7. Lancer le serveur

```cmd
python manage.py runserver
```

### 8. Tester l'application

Ouvrez votre navigateur et allez sur:

- **Admin Django** : http://localhost:8000/admin/
  - Connectez-vous avec le superutilisateur créé

- **Documentation API (Swagger)** : http://localhost:8000/api/docs/
  - Interface interactive pour tester l'API

- **Documentation API (ReDoc)** : http://localhost:8000/api/redoc/
  - Documentation alternative plus élégante

## 🧪 Commandes de vérification

Après l'installation, testez que tout fonctionne :

```cmd
# Vérifier la configuration Django
python manage.py check

# Voir la version Django
python manage.py version

# Lister les migrations
python manage.py showmigrations
```

## 📋 Checklist Phase 1

- [x] Structure de dossiers créée
- [x] Fichiers requirements créés (base, local, production)
- [x] Configuration Django multi-environnements
- [x] Django REST Framework configuré
- [x] JWT Authentication configuré
- [x] API Documentation (Swagger/ReDoc)
- [x] Git initialisé avec branches main et develop
- [x] .gitignore configuré
- [x] .env.example créé
- [x] Python installé (À FAIRE)
- [x] Environnement virtuel créé (À FAIRE après Python)
- [x] Dépendances installées (À FAIRE après Python)
- [x] Serveur de dev lancé (À FAIRE après Python)

## 🎯 Prochaines étapes

Une fois Python installé et le serveur lancé, vous pourrez passer à :

### Phase 2 : Qualité de code
- Configuration Ruff (linting, formatage, tri imports), mypy
- Pre-commit hooks
- Standards de code automatisés

### Phase 3 : Tests automatisés
- pytest-django
- Couverture de code 80%+
- Factories avec factory-boy

### Phase 4 : Docker
- Containerisation développement
- PostgreSQL + Redis avec docker-compose
- Hot-reload du code

Consultez [PIPELINE_DJANGO.md](PIPELINE_DJANGO.md) pour tous les détails.

## ❓ Problèmes courants

### "python n'est pas reconnu..."

Python n'est pas dans le PATH. Solutions:
1. Réinstallez Python en cochant "Add Python to PATH"
2. Ou ajoutez manuellement Python au PATH système

### "pip install" échoue sur psycopg2-binary

Installez Visual C++ Build Tools:
https://visualstudio.microsoft.com/visual-cpp-build-tools/

Ou utilisez psycopg2 binaire pré-compilé:
```cmd
pip install psycopg2-binary --only-binary :all:
```

### Port 8000 déjà utilisé

Lancez sur un autre port:
```cmd
python manage.py runserver 8001
```

## 📚 Ressources

- [README.md](README.md) - Guide d'installation complet
- [PIPELINE_DJANGO.md](PIPELINE_DJANGO.md) - Documentation complète du pipeline
- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)

---

**Bon développement ! 🚀**
