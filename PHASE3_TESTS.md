# Phase 3 - Tests automatisés et authentification ✅

## Résumé

Cette phase implémente un système de tests automatisés complet avec pytest, ainsi qu'une application utilisateur complète avec authentification par email.

## Ce qui a été créé

### 1. Applications Django

#### apps/core
- **models.py** : Modèle abstrait `TimeStampedModel` avec `created_at` et `updated_at`
- Utilisé comme classe de base pour tous les modèles nécessitant un suivi temporel

#### apps/users
- **models.py** : Modèle User personnalisé avec authentification par email
  - Email comme identifiant unique (pas de username)
  - Champs : `email`, `first_name`, `last_name`, `is_verified`, `is_active`, `is_staff`, `is_superuser`
  - Manager personnalisé `UserManager` pour `create_user()` et `create_superuser()`

- **serializers.py** : 3 sérialiseurs DRF
  - `UserSerializer` : Lecture des données utilisateur
  - `UserCreateSerializer` : Création d'utilisateur avec validation de mot de passe
  - `UserUpdateSerializer` : Mise à jour partielle (PATCH)

- **views.py** : ViewSet complet avec actions personnalisées
  - `UserViewSet` : CRUD complet
  - `/api/users/me/` : Récupérer l'utilisateur connecté
  - `/api/users/update_me/` : Mettre à jour son propre profil
  - Permissions : `AllowAny` pour inscription, `IsAuthenticated` pour le reste

- **admin.py** : Interface d'administration Django
  - Formulaires personnalisés pour création/modification
  - Liste avec filtres (email, actif, staff, vérifié)
  - Actions en masse (activer/désactiver, vérifier)

- **urls.py** : Routes API avec DRF Router

### 2. Infrastructure de tests

#### Configuration
- **pytest.ini** : Configuration pytest avec marqueurs personnalisés
- **pyproject.toml** : Configuration coverage (80% minimum)
- **conftest.py** : 6 fixtures globales réutilisables

#### Fixtures pytest (conftest.py)
```python
@pytest.fixture
def api_client() -> APIClient
    # Client API non authentifié

@pytest.fixture
def authenticated_client(api_client, user) -> APIClient
    # Client API avec JWT token

@pytest.fixture
def user(db) -> get_user_model()
    # Utilisateur standard

@pytest.fixture
def admin_user(db) -> get_user_model()
    # Utilisateur administrateur

@pytest.fixture
def user_data() -> dict
    # Données valides pour créer un utilisateur
```

#### Factories (factories.py)
Factory Boy pour générer des données de test réalistes :
- `UserFactory` : Utilisateur avec email/nom Faker
- `AdminUserFactory` : Superutilisateur
- `VerifiedUserFactory` : Utilisateur vérifié

### 3. Suite de tests complète

#### tests/test_models.py (13 tests)
- Création d'utilisateur normal
- Création de superutilisateur
- Validation des champs obligatoires
- Unicité de l'email
- Méthodes `get_full_name()` / `get_short_name()`
- Factories

#### tests/test_api_users.py (17+ tests)
- **Registration** : Inscription valide, validation email/mot de passe
- **List** : Liste requiert authentification
- **Detail** : Récupération d'un utilisateur
- **Me Endpoint** : `/api/users/me/` pour utilisateur connecté
- **Update** : Modifications partielles et complètes

#### tests/test_serializers.py (11 tests)
- Validation des champs
- Validation du mot de passe (longueur, confirmation)
- Mot de passe non retourné dans la sortie
- Mises à jour partielles

**Total : 41+ tests couvrant modèles, API et sérialiseurs**

## Configuration Django appliquée

### settings/base.py
```python
AUTH_USER_MODEL = 'users.User'  # Modèle User personnalisé

INSTALLED_APPS = [
    # ...
    'apps.core',
    'apps.users',
]
```

### urls.py
```python
urlpatterns = [
    # ...
    path('api/', include('apps.users.urls')),
]
```

## Prochaines étapes

### 1. Installation des dépendances
```bash
cd c:\Users\joe\dev\django\pipeline
pip install -r requirements/local.txt
```

### 2. Créer la base de données
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Créer un superutilisateur
```bash
python manage.py createsuperuser
```

### 4. Lancer les tests
```bash
# Tous les tests
pytest

# Avec coverage
pytest --cov=apps --cov-report=html

# Tests spécifiques
pytest tests/test_models.py
pytest tests/test_api_users.py -v
pytest -k "test_user_creation"

# Avec marqueurs
pytest -m unit  # Tests unitaires uniquement
pytest -m "not slow"  # Exclure les tests lents
```

### 5. Installer les hooks pre-commit
```bash
pre-commit install
pre-commit run --all-files  # Test initial
```

### 6. Lancer le serveur de développement
```bash
python manage.py runserver
```

Accédez ensuite à :
- Admin : http://127.0.0.1:8000/admin/
- API : http://127.0.0.1:8000/api/users/
- Swagger : http://127.0.0.1:8000/api/schema/swagger-ui/
- ReDoc : http://127.0.0.1:8000/api/redoc/

## Endpoints API disponibles

### Authentification JWT
- `POST /api/token/` : Obtenir access + refresh tokens
  ```json
  {
    "email": "user@example.com",
    "password": "password123"
  }
  ```
- `POST /api/token/refresh/` : Rafraîchir l'access token
- `POST /api/token/verify/` : Vérifier un token

### Users
- `POST /api/users/` : Créer un compte (public)
- `GET /api/users/` : Liste des utilisateurs (authentifié)
- `GET /api/users/{id}/` : Détails utilisateur (authentifié)
- `GET /api/users/me/` : Mon profil (authentifié)
- `PATCH /api/users/update_me/` : Mettre à jour mon profil (authentifié)
- `PUT/PATCH /api/users/{id}/` : Modifier utilisateur (authentifié)
- `DELETE /api/users/{id}/` : Supprimer utilisateur (authentifié)

## Exemple d'utilisation de l'API

### 1. Créer un compte
```bash
curl -X POST http://127.0.0.1:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "SecurePass123!",
    "password_confirm": "SecurePass123!",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### 2. Obtenir un token JWT
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "SecurePass123!"
  }'
```

Réponse :
```json
{
  "access": "eyJ0eXAiOiJKV1QiLC...",
  "refresh": "eyJ0eXAiOiJKV1QiLC..."
}
```

### 3. Utiliser le token pour accéder aux endpoints protégés
```bash
curl -X GET http://127.0.0.1:8000/api/users/me/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLC..."
```

## Outils de qualité du code

### Formatage automatique
```bash
black .
isort .
```

### Linting
```bash
ruff check .
ruff check --fix .
```

### Type checking
```bash
mypy apps/
```

### Tout en une fois (via pre-commit)
```bash
pre-commit run --all-files
```

## Structure des tests

```
tests/
├── conftest.py           # Fixtures globales
├── factories.py          # Factory Boy factories
├── test_models.py        # Tests unitaires des modèles
├── test_api_users.py     # Tests d'intégration API
└── test_serializers.py   # Tests des sérialiseurs
```

## Bonnes pratiques implémentées

✅ **Tests isolés** : Chaque test utilise une base de données temporaire  
✅ **Fixtures réutilisables** : `authenticated_client`, `user`, `admin_user`  
✅ **Factories** : Génération de données cohérentes avec Faker  
✅ **Coverage** : Objectif minimum de 80%  
✅ **Assertions claires** : API status codes, données retournées, validation  
✅ **Organisation** : Tests groupés par classe (TestUserRegistration, TestUserList, etc.)  
✅ **Marqueurs pytest** : `@pytest.mark.unit`, `@pytest.mark.integration`  
✅ **Authentication tests** : Vérification des permissions (publique vs authentifié)  

## Métriques

- **41+ tests** automatisés
- **3 fixtures** principales (api_client, authenticated_client, user)
- **3 factories** Factory Boy
- **3 sérialiseurs** DRF (CRUD complet)
- **6 endpoints** API + 2 actions personnalisées
- **Couverture cible** : 80% minimum

## Documentation associée

- **PIPELINE_DJANGO.md** : Plan complet des 10 phases
- **GETTING_STARTED.md** : Installation de Python et démarrage
- **QUALITY_TOOLS.md** : Guide des outils de qualité (Ruff, Black, pytest, etc.)
- **CONTRIBUTING.md** : Guide de contribution
- **README.md** : Vue d'ensemble du projet

## Phase suivante

**Phase 4 - Conteneurisation Docker** :
- Dockerfile multi-stage
- docker-compose.yml avec PostgreSQL + Redis
- Optimisation des images
- Variables d'environnement

---

✅ **Phase 3 complétée avec succès !**
