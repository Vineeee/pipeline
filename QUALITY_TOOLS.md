# Guide des Outils de Qualité de Code

> **Phase 2 - Qualité de code et standards**

## 📋 Installation des outils

Après avoir activé votre environnement virtuel :

```cmd
pip install -r requirements\local.txt
```

Cela installe automatiquement :
- ✅ **Ruff** - Linter, formateur et trieur d’imports ultra-rapide
- ✅ **mypy** - Vérificateur de types
- ✅ **pytest** - Framework de tests
- ✅ **pre-commit** - Gestionnaire de hooks Git

## 🔧 Configuration

Tous les outils sont configurés dans :
- `pyproject.toml` - Configuration centralisée
- `.pre-commit-config.yaml` - Hooks Git
- `pytest.ini` - Configuration tests

## 🚀 Utilisation

### 1. Pre-commit Hooks (Recommandé)

Les hooks s'exécutent automatiquement avant chaque commit :

```cmd
# Installer les hooks
pre-commit install

# Tester sur tous les fichiers
pre-commit run --all-files
```

Désormais, à chaque `git commit`, le code sera automatiquement :
- ✅ Formaté avec Ruff
- ✅ Imports triés avec Ruff
- ✅ Vérifié avec Ruff (linting)
- ✅ Contrôlé pour sécurité avec Bandit

### 2. Commandes Manuelles

#### Ruff (Linting)

```cmd
# Vérifier tout le code
ruff check apps\ config\

# Corriger automatiquement
ruff check apps\ config\ --fix

# Vérifier un fichier spécifique
ruff check apps\users\models.py
```

#### Ruff (Formatage)

```cmd
# Formater tout le code (remplace Black)
ruff format apps\ config\

# Vérifier sans modifier
ruff format --check apps\ config\

# Formater un fichier
ruff format apps\users\models.py
```

#### mypy (Types)

```cmd
# Vérifier types
mypy apps\ config\

# Vérifier avec rapport détaillé
mypy apps\ config\ --verbose
```

### 3. Tout-en-un

Script pour vérifier la qualité globale :

```cmd
# Windows
ruff check apps\ config\ ; ruff format --check apps\ config\ ; mypy apps\ config\
```

## 📊 Workflow de Développement Recommandé

### Avant de committer :

```cmd
# 1. Formater le code
ruff format apps\ config\

# 2. Vérifier avec Ruff
ruff check apps\ config\ --fix

# 3. (Optionnel) Vérifier types
mypy apps\ config\

# 4. Lancer tests
pytest

# 5. Commit (pre-commit s'exécute automatiquement)
git add .
git commit -m "feat: ajout nouvelle fonctionnalité"
```

### Pendant le développement :

Configurez votre éditeur pour :
- Formater à la sauvegarde (Ruff)
- Afficher les erreurs Ruff en temps réel
- Trier les imports automatiquement (Ruff)

**VS Code** : Installez l'extension
- Ruff (charliermarsh.ruff)

Ajoutez dans `.vscode/settings.json` :
```json
{
    "python.linting.enabled": true,
    "[python]": {
        "editor.defaultFormatter": "charliermarsh.ruff",
        "editor.formatOnSave": true,
        "editor.codeActionsOnSave": {
            "source.organizeImports": true,
            "source.fixAll": true
        }
    }
}
```

## 🎯 Standards de Code

### Longueur de ligne : 88 caractères
Configuré dans Ruff.

### Import Order (Ruff)
```python
# 1. Future imports
from __future__ import annotations

# 2. Standard library
import os
import sys

# 3. Django
from django.db import models
from django.conf import settings

# 4. Third-party
import requests
from rest_framework import serializers

# 5. Local
from apps.users.models import User
from config.settings import base
```

### Docstrings : Google Style
```python
def my_function(arg1: str, arg2: int) -> bool:
    """Courte description de la fonction.

    Description plus détaillée si nécessaire.

    Args:
        arg1: Description du premier argument.
        arg2: Description du second argument.

    Returns:
        Description de la valeur de retour.

    Raises:
        ValueError: Si arg2 est négatif.
    """
    if arg2 < 0:
        raise ValueError("arg2 doit être positif")
    return True
```

## 🔍 Erreurs Communes et Solutions

### "Module X has no attribute Y" (mypy)

Ajoutez le module dans `pyproject.toml` :
```toml
[[tool.mypy.overrides]]
module = ["problematic_module.*"]
ignore_missing_imports = true
```

### "Line too long" malgré Ruff format

Ruff format respecte la limite de 88 caractères. Vérifiez `pyproject.toml` :
```toml
[tool.ruff]
line-length = 88
```

### Pre-commit trop lent

Désactivez mypy dans `.pre-commit-config.yaml` (section commentée).

### Import order conflicts

Ruff intègre le tri des imports avec la règle "I". La configuration est dans `[tool.ruff.lint.isort]`.

## 📈 Métriques de Qualité

### À chaque commit :
- ✅ **0 erreur** Ruff
- ✅ **Code formaté** avec Ruff
- ✅ **Imports** triés avec Ruff
- ✅ **Tests** passent (Phase 3)
- ✅ **Coverage** ≥ 80% (Phase 3)

### Commandes de vérification :

```cmd
# Résumé qualité
ruff check apps\ config\ --statistics

# Rapport mypy détaillé
mypy apps\ config\ --html-report mypy-report

# Coverage (après Phase 3)
pytest --cov --cov-report=html
```

## 🛠️ Désactiver temporairement

### Dans le code (à éviter) :
```python
# ruff: noqa: E501
long_line_that_should_not_be_checked = "very long string..."

# type: ignore
problematic_type = something  # type: ignore[attr-defined]
```

### Pour un fichier entier :
```python
# ruff: noqa
# Tout le fichier ignoré
```

## 🔄 Mise à jour des outils

```cmd
# Mettre à jour pre-commit hooks
pre-commit autoupdate

# Mettre à jour packages
pip install --upgrade ruff mypy pytest
```

## 📚 Documentation

- [Ruff](https://docs.astral.sh/ruff/)
- [mypy](https://mypy.readthedocs.io/)
- [pre-commit](https://pre-commit.com/)

## ✅ Checklist Phase 2

- [x] `pyproject.toml` créé et configuré
- [x] `.pre-commit-config.yaml` créé
- [x] `pytest.ini` créé
- [ ] Pre-commit hooks installés (`pre-commit install`)
- [ ] Code formaté (`ruff format apps/ config/`)
- [ ] Linting passé (`ruff check apps/ config/`)

## 🎓 Prochaines Étapes

Passez à la **Phase 3 : Tests automatisés** pour :
- Configurer pytest-django
- Créer les premiers tests
- Atteindre 80% de couverture

Voir [PIPELINE_DJANGO.md](PIPELINE_DJANGO.md) pour les détails.
