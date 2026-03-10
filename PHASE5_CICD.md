# Phase 5 - CI/CD Pipeline avec GitHub Actions ✅

## Résumé

Cette phase implémente un pipeline CI/CD complet avec GitHub Actions pour automatiser les tests, le linting, les vérifications de sécurité et le déploiement automatique vers Render.

## Pourquoi GitHub Actions ?

✅ **Gratuit** : 2000 minutes/mois pour repos privés, illimité pour repos publics  
✅ **Intégré** : Native à GitHub, pas de service externe  
✅ **Services Docker** : PostgreSQL et Redis disponibles pour tests  
✅ **Matrix builds** : Tests sur Python 3.11 et 3.12  
✅ **Caching** : Cache automatique des dépendances pip  

> **Note** : Le CI/CD utilise Docker (PostgreSQL + Redis) dans le cloud GitHub, pas d'impact sur votre machine locale.

## Ce qui a été créé

### 1. Workflow CI - Tests et Qualité du Code

**Fichier** : [.github/workflows/ci.yml](.github/workflows/ci.yml)

#### Job 1: Code Quality (Linting)

**Durée** : ~2-3 minutes

**Actions** :
- ✅ Lint avec Ruff (erreurs E/W/F/I/B/C4/DJ/UP/SIM)
- ✅ Format check avec Ruff Format
- ✅ Import sort check avec isort
- ✅ Type checking avec mypy (continue si erreurs)

**Se déclenche sur** :
- Push sur `main` ou `develop`
- Pull requests vers `main` ou `develop`

**Commande locale équivalente** :
```bash
ruff check apps/ config/ tests/
ruff format --check apps/ config/ tests/
isort --check-only apps/ config/ tests/
mypy apps/ config/
```

#### Job 2: Tests (Matrix Python 3.11 + 3.12)

**Durée** : ~4-6 minutes par version Python

**Services disponibles** :
- PostgreSQL 15 (port 5432)
- Redis 7 (port 6379)

**Actions** :
- ✅ Installation dépendances avec cache pip
- ✅ Migrations Django
- ✅ Tests pytest avec coverage 80% minimum
- ✅ Upload coverage vers Codecov (Python 3.11 uniquement)

**Variables d'environnement** :
```yaml
DATABASE_URL: postgresql://postgres:postgres@localhost:5432/test_db
REDIS_URL: redis://localhost:6379/0
SECRET_KEY: test-secret-key-for-ci-must-be-at-least-50-chars-long
```

**Commande locale équivalente** :
```bash
pytest --cov=apps --cov-report=xml --cov-report=term-missing --cov-fail-under=80
```

#### Job 3: Security Checks

**Durée** : ~2-3 minutes

**Actions** :
- ✅ **Bandit** : Scan code pour vulnérabilités Python (backend)
- ✅ **Safety** : Scan dépendances pour CVE connus
- ✅ **TruffleHog** : Détection de secrets exposés (tokens, mots de passe)

**Commandes locales équivalentes** :
```bash
bandit -r apps/ config/ -ll
safety check
```

**Configuration** : Les checks de sécurité sont en `continue-on-error: true` pour ne pas bloquer le CI si warning.

### 2. Workflow Deploy - Déploiement Automatique

**Fichier** : [.github/workflows/deploy.yml](.github/workflows/deploy.yml)

**Se déclenche sur** :
- Push sur `main` → Déploiement **Production**
- Push sur `develop` → Déploiement **Staging**
- Manuel via `workflow_dispatch`

**Actions** :
1. Checkout du code
2. Déploiement vers Render (via API)
3. Notification du statut
4. Création résumé déploiement

**Environnements GitHub** :
- `production` (branche main)
- `staging` (branche develop)

**GitHub Secrets requis** :
- `RENDER_API_KEY` - Clé API Render
- `RENDER_SERVICE_ID_PROD` - ID service production
- `RENDER_SERVICE_ID_STAGING` - ID service staging

## Configuration GitHub

### 1. Protection des branches

**Repository → Settings → Branches → Add rule**

#### Branch name pattern: `main`
- ✅ Require a pull request before merging
- ✅ Require approvals: 1
- ✅ Require status checks to pass before merging
  - Required checks:
    - `Code Quality`
    - `Tests (Python 3.11)`
    - `Tests (Python 3.12)`
    - `Security Checks`
- ✅ Require branches to be up to date before merging
- ✅ Do not allow bypassing the above settings

#### Branch name pattern: `develop`
- ✅ Require a pull request before merging
- ✅ Require status checks to pass before merging
  - Required checks:
    - `Code Quality`
    - `Tests (Python 3.11)`
    - `Security Checks` (optionnel)

### 2. GitHub Secrets

**Repository → Settings → Secrets and variables → Actions → New repository secret**

#### Secrets à ajouter :

**RENDER_API_KEY** :
1. Se connecter à Render : https://dashboard.render.com/
2. Account Settings → API Keys
3. Create API Key
4. Copier la clé
5. Ajouter dans GitHub Secrets

**RENDER_SERVICE_ID_PROD** :
1. Dashboard Render → Service Production
2. Copier le Service ID depuis l'URL : `https://dashboard.render.com/web/srv-XXXXX`
3. La partie `srv-XXXXX` est le Service ID
4. Ajouter dans GitHub Secrets

**RENDER_SERVICE_ID_STAGING** :
1. Dashboard Render → Service Staging
2. Copier le Service ID
3. Ajouter dans GitHub Secrets

### 3. GitHub Environments (Optionnel - Protection supplémentaire)

**Repository → Settings → Environments**

#### Production
- **Protection rules** :
  - Required reviewers: 1
  - Wait timer: 5 minutes (temps de réflexion avant deploy prod)
  - Deployment branches: `main` only

#### Staging
- **Protection rules** :
  - Deployment branches: `develop` only

### 4. Codecov (Coverage reporting - Optionnel)

**Inscription** : https://codecov.io/

1. Se connecter avec GitHub
2. Autoriser accès au repository
3. Copier le token Codecov
4. Ajouter secret `CODECOV_TOKEN` dans GitHub Secrets

**Badge dans README** :
```markdown
[![codecov](https://codecov.io/gh/username/repo/branch/main/graph/badge.svg)](https://codecov.io/gh/username/repo)
```

## Workflow de Développement

### Nouvelle fonctionnalité

```bash
# 1. Créer branche feature depuis develop
git checkout develop
git pull origin develop
git checkout -b feature/nouvelle-fonctionnalite

# 2. Développer et committer
git add .
git commit -m "feat: ajouter nouvelle fonctionnalité"

# 3. Pousser vers GitHub
git push origin feature/nouvelle-fonctionnalite

# 4. Créer Pull Request vers develop
# GitHub → Pull Requests → New Pull Request
# Base: develop ← Compare: feature/nouvelle-fonctionnalite

# 5. CI se déclenche automatiquement
# - Code Quality
# - Tests (Python 3.11 + 3.12)
# - Security Checks

# 6. Après approbation et CI vert, merger
# develop reçoit auto-deploy vers Staging

# 7. Tester sur Staging
# https://<service>-staging.onrender.com

# 8. Si OK, créer PR develop → main
# CI se déclenche à nouveau

# 9. Après merge dans main
# Auto-deploy vers Production
```

### Hotfix Production

```bash
# 1. Créer branche hotfix depuis main
git checkout main
git pull origin main
git checkout -b hotfix/correction-urgente

# 2. Corriger le bug
git add .
git commit -m "fix: correction bug critique"

# 3. Pousser et créer PR vers main ET develop
git push origin hotfix/correction-urgente

# 4. Merge dans main (deploy prod immédiat)
# 5. Merge dans develop (pour avoir le fix en staging)
```

## Aperçu des Workflows

### CI Workflow (Tests & Linting)

```
Push/PR → main/develop
    ↓
┌─────────────────────────────────────┐
│  Job: Code Quality (2-3 min)        │
│  - Ruff lint                        │
│  - Ruff format check                │
│  - isort check                      │
│  - mypy (continue-on-error)         │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Job: Tests - Matrix (4-6 min/py)   │
│  Python 3.11:                       │
│    - PostgreSQL 15 service          │
│    - Redis 7 service                │
│    - Migrations                     │
│    - pytest --cov (80%+)            │
│    - Upload Codecov                 │
│  Python 3.12:                       │
│    - (same as 3.11)                 │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│  Job: Security Checks (2-3 min)     │
│  - Bandit (Python vulns)            │
│  - Safety (dependency CVEs)         │
│  - TruffleHog (secrets scan)        │
└─────────────────────────────────────┘
    ↓
✅ All checks passed → PR can be merged
```

### Deploy Workflow

```
Push → main
    ↓
┌─────────────────────────────────────┐
│  Job: Deploy to Production          │
│  Environment: production            │
│  - Checkout code                    │
│  - Deploy to Render (API)           │
│  - Wait for success                 │
│  - Create summary                   │
└─────────────────────────────────────┘
    ↓
✅ Production deployed

Push → develop
    ↓
┌─────────────────────────────────────┐
│  Job: Deploy to Staging             │
│  Environment: staging               │
│  - Checkout code                    │
│  - Deploy to Render (API)           │
│  - Wait for success                 │
│  - Create summary                   │
└─────────────────────────────────────┘
    ↓
✅ Staging deployed
```

## Badges pour README

Ajouter ces badges en haut du README.md :

```markdown
![CI](https://github.com/username/repo/workflows/CI%20-%20Tests%20%26%20Linting/badge.svg?branch=main)
![Deploy](https://github.com/username/repo/workflows/Deploy/badge.svg?branch=main)
[![codecov](https://codecov.io/gh/username/repo/branch/main/graph/badge.svg)](https://codecov.io/gh/username/repo)
```

Remplacer `username/repo` par votre repository GitHub.

## Commandes Utiles

### Tester localement avant push

```bash
# Simuler job Code Quality
ruff check apps/ config/ tests/
ruff format --check apps/ config/ tests/
isort --check-only apps/ config/ tests/
mypy apps/ config/

# Simuler job Tests
pytest --cov=apps --cov-report=term-missing --cov-fail-under=80

# Simuler job Security
bandit -r apps/ config/ -ll
safety check

# Tout en une fois (via pre-commit)
pre-commit run --all-files
```

### Déclencher workflow manuellement

**Via GitHub UI** :
1. Actions → Deploy
2. Run workflow
3. Choisir branche (main ou develop)
4. Run workflow

**Via GitHub CLI** :
```bash
gh workflow run deploy.yml --ref main
```

### Voir logs des workflows

**Via GitHub UI** :
1. Actions → Choisir workflow
2. Cliquer sur run
3. Voir logs de chaque job

**Via GitHub CLI** :
```bash
# Lister runs
gh run list

# Voir logs d'un run
gh run view <run-id> --log
```

## Optimisations

### Cache des dépendances

✅ Déjà configuré avec `cache: 'pip'` dans setup-python@v5

**Gain** : ~30-60 secondes par job

### Tests parallèles

Ajouter dans pytest.ini :
```ini
[pytest]
addopts = -n auto  # Parallélisation automatique
```

**Gain** : ~30-50% temps d'exécution

### Conditional jobs

Pour ne lancer Security que sur main :
```yaml
security:
  if: github.ref == 'refs/heads/main'
```

## Dépannage

### ❌ "Tests failed" - Coverage < 80%

**Solution** : Ajouter des tests ou ajuster le seuil dans `.github/workflows/ci.yml` :
```yaml
run: pytest --cov=apps --cov-report=term-missing --cov-fail-under=70
```

### ❌ "Ruff check failed"

**Solution** :
```bash
# Fixer automatiquement
ruff check --fix apps/ config/ tests/

# Commiter
git add .
git commit -m "fix: ruff linting errors"
```

### ❌ "Deploy failed - Invalid API key"

**Solution** : Vérifier GitHub Secrets :
1. Settings → Secrets → Actions
2. Vérifier `RENDER_API_KEY` est défini
3. Régénérer la clé sur Render si nécessaire

### ❌ "Service not found"

**Solution** : Vérifier Service ID :
1. Dashboard Render → Service
2. URL : `https://dashboard.render.com/web/srv-XXXXX`
3. Copier `srv-XXXXX`
4. Vérifier dans GitHub Secrets

### ❌ "Database connection failed in tests"

**Solution** : Les services PostgreSQL/Redis doivent démarrer avant les tests. C'est déjà configuré avec `health-cmd` dans le workflow.

Si problème persiste, ajouter un wait :
```yaml
- name: Wait for PostgreSQL
  run: |
    until pg_isready -h localhost -p 5432; do
      sleep 1
    done
```

## Métriques CI/CD

### Durée typique des workflows

- **Code Quality** : 2-3 minutes
- **Tests (Python 3.11)** : 4-6 minutes
- **Tests (Python 3.12)** : 4-6 minutes
- **Security Checks** : 2-3 minutes
- **Deploy** : 3-5 minutes

**Total CI** : ~8-12 minutes (jobs en parallèle)  
**Total CD** : ~3-5 minutes

### Consommation minutes GitHub Actions

**Par push sur develop/main** :
- CI : ~12 minutes
- CD : ~5 minutes
- **Total** : ~17 minutes

**Pour 1 mois** (estimation 50 push/mois) :
- 50 × 17 = 850 minutes
- Limite gratuite : 2000 minutes/mois
- **Reste** : 1150 minutes

## Prochaines Étapes

Après Phase 5, vous pouvez :

1. ✅ **Développer avec confiance** : CI valide automatiquement chaque PR
2. ✅ **Deploy automatique** : Push `develop` → Staging, push `main` → Production
3. ✅ **Monitorer** : Codecov pour coverage, GitHub Actions pour historique
4. ⏭️ **Phase 6** : Configuration environnements et déploiement Render
5. ⏭️ **Phase 7** : Monitoring avec Sentry

---

✅ **Phase 5 terminée avec succès !**

Votre projet dispose maintenant d'un pipeline CI/CD complet et automatisé.
