# Guide de Contribution

Merci de votre intérêt pour contribuer à ce projet Django !

## 🚀 Configuration Initiale

### 1. Fork et Clone

```bash
git clone https://github.com/votre-username/django-pipeline.git
cd django-pipeline
```

### 2. Créer l'environnement

```cmd
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements\local.txt
```

### 3. Installer pre-commit

```cmd
pre-commit install
```

### 4. Créer le fichier .env

```cmd
copy .env.example .env
```

### 5. Lancer les migrations

```cmd
python manage.py migrate
```

## 📝 Workflow de Contribution

### 1. Créer une branche

```bash
git checkout develop
git pull origin develop
git checkout -b feature/nom-de-la-fonctionnalite
```

Types de branches :
- `feature/` - Nouvelles fonctionnalités
- `bugfix/` - Corrections de bugs
- `hotfix/` - Corrections urgentes
- `docs/` - Documentation
- `refactor/` - Refactoring

### 2. Développer

Respectez les standards :
- ✅ Code formaté avec Black
- ✅ Imports triés avec isort
- ✅ Lint avec Ruff (0 erreur)
- ✅ Tests ajoutés ou mis à jour
- ✅ Coverage maintenu ≥ 80%

Commandes utiles :
```cmd
# Formater
black apps\ config\
isort apps\ config\

# Vérifier
ruff check apps\ config\

# Tests
pytest
```

### 3. Committer

Format des commits (Conventional Commits) :
```
type(scope): description courte

Description détaillée optionnelle.

Closes #123
```

**Types** :
- `feat` - Nouvelle fonctionnalité
- `fix` - Correction de bug
- `docs` - Documentation
- `style` - Formatage, points-virgules manquants, etc.
- `refactor` - Refactoring de code
- `test` - Ajout/modification de tests
- `chore` - Maintenance, dépendances

**Exemples** :
```bash
git commit -m "feat(users): add email verification"
git commit -m "fix(api): correct pagination bug on list endpoint"
git commit -m "docs(readme): update installation steps"
git commit -m "test(users): add registration tests"
```

### 4. Pousser et créer Pull Request

```bash
git push origin feature/nom-de-la-fonctionnalite
```

Sur GitHub :
1. Créer Pull Request vers `develop`
2. Remplir le template
3. Attendre review

## ✅ Checklist PR

Avant de créer votre PR :

- [ ] Code formaté (`black apps/ config/`)
- [ ] Imports triés (`isort apps/ config/`)
- [ ] Lint passé (`ruff check apps/ config/`)
- [ ] Tests ajoutés/mis à jour
- [ ] Tous les tests passent (`pytest`)
- [ ] Coverage ≥ 80% (`pytest --cov`)
- [ ] Documentation mise à jour si nécessaire
- [ ] Migration créée si modèles modifiés
- [ ] Pas de `print()` ou `debugger` oubliés
- [ ] Commit messages suivent Conventional Commits

## 🧪 Tests

### Écrire des tests

Utilisez pytest-django :

```python
import pytest
from rest_framework import status
from rest_framework.test import APIClient

@pytest.mark.django_db
class TestUserAPI:
    def test_user_creation(self, api_client):
        response = api_client.post('/api/users/', {
            'email': 'test@example.com',
            'password': 'securepass123'
        })
        assert response.status_code == status.HTTP_201_CREATED
```

### Lancer les tests

```cmd
# Tous les tests
pytest

# Tests spécifiques
pytest tests/test_users.py

# Avec couverture
pytest --cov

# Tests rapides (skip slow)
pytest -m "not slow"
```

## 📊 Standards de Code

### Python

- **Version** : Python 3.11+
- **Style** : Black (88 caractères)
- **Linting** : Ruff
- **Types** : Optionnels mais encouragés (mypy)

### Django

- **Version** : Django 5.0+
- **Apps** : Placées dans `apps/`
- **Settings** : Multi-environnements (`config/settings/`)
- **Tests** : pytest-django

### API (Django REST Framework)

- **Authentication** : JWT (SimplJWT)
- **Serializers** : Un par modèle minimum
- **ViewSets** : Préféré aux vues génériques
- **Permissions** : Toujours définies explicitement

### Documentation

- **Docstrings** : Google Style
- **API** : Automatique via drf-spectacular
- **README** : Mis à jour si nécessaire

## 🔍 Code Review

### Pour les contributeurs

- Répondez aux commentaires rapidement
- Faites les modifications demandées
- Ne prenez pas les critiques personnellement

### Pour les reviewers

- Soyez constructif et respectueux
- Pointez les bonnes pratiques
- Testez localement si nécessaire

### Critères d'approbation

- ✅ Code clair et maintenable
- ✅ Tests appropriés
- ✅ Pas de régression
- ✅ Documentation à jour
- ✅ Performance acceptable

## 🚫 Ce qu'il ne faut PAS faire

- ❌ Commiter sur `main` directement
- ❌ Merger sans review
- ❌ Inclure des secrets/credentials
- ❌ Laisser du code commenté
- ❌ Casser les tests existants
- ❌ Diminuer la couverture de tests
- ❌ Ignorer les erreurs de linting

## 🐛 Rapporter des Bugs

Utilisez le template de bug :

**Titre** : Description courte

**Description** :
- Comportement attendu
- Comportement actuel
- Étapes pour reproduire
- Logs/Stacktrace si applicable

**Environnement** :
- OS : Windows/Linux/Mac
- Python : 3.11/3.12
- Django : 5.0.x

## 💡 Proposer des Fonctionnalités

Créez d'abord une issue pour discussion :

**Titre** : [FEATURE] Description

**Description** :
- Problème résolu
- Solution proposée
- Alternatives considérées
- Impact sur le projet

## 📚 Ressources

- [PIPELINE_DJANGO.md](PIPELINE_DJANGO.md) - Pipeline complet
- [QUALITY_TOOLS.md](QUALITY_TOOLS.md) - Outils de qualité
- [Django Documentation](https://docs.djangoproject.com/)
- [DRF Documentation](https://www.django-rest-framework.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)

## 🤝 Code of Conduct

- Soyez respectueux et inclusif
- Acceptez les critiques constructives
- Focalisez sur le meilleur pour le projet
- Aidez les nouveaux contributeurs

## ❓ Questions

Pour toute question :
- Ouvrez une issue avec le tag `question`
- Contactez les mainteneurs
- Consultez la documentation existante

---

**Merci de contribuer ! 🎉**
