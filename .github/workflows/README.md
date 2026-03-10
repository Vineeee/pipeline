# GitHub Actions Workflows

Ce dossier contient les workflows GitHub Actions pour le CI/CD du projet.

## Workflows disponibles

### ci.yml - Tests et Qualité du Code

**Se déclenche sur** :
- Push sur `main` ou `develop`
- Pull requests vers `main` ou `develop`

**Jobs** :
1. **Code Quality** : Linting (Ruff), formatage, imports, types
2. **Tests** : Matrix Python 3.11 + 3.12 avec PostgreSQL + Redis
3. **Security Checks** : Bandit, Safety, TruffleHog

**Durée** : ~8-12 minutes

### deploy.yml - Déploiement Automatique

**Se déclenche sur** :
- Push sur `main` → Déploiement Production
- Push sur `develop` → Déploiement Staging
- Manuel via workflow_dispatch

**Actions** :
- Déploiement vers Render via API
- Notification et résumé de déploiement

**Durée** : ~3-5 minutes

## Configuration requise

### GitHub Secrets

Ajouter dans **Settings → Secrets and variables → Actions** :

- `RENDER_API_KEY` : Clé API Render
- `RENDER_SERVICE_ID_PROD` : ID service production
- `RENDER_SERVICE_ID_STAGING` : ID service staging

### Protection des branches

**main** :
- Require PR + 1 approval
- Require status checks: Code Quality, Tests, Security

**develop** :
- Require PR
- Require status checks: Code Quality, Tests

## Documentation complète

Voir [PHASE5_CICD.md](../PHASE5_CICD.md) pour la documentation détaillée.
