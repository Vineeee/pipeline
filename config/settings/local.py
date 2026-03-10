"""
Django settings - Local/Development environment.

Utilise SQLite par defaut pour un developpement simple et leger.
Pour utiliser PostgreSQL en local, definissez DATABASE_URL dans .env
"""

import os

from .base import *  # noqa: F403

# Debug mode
DEBUG = True

# Allowed hosts
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# Database - SQLite par defaut (leger et simple)
# Pour PostgreSQL, definissez DATABASE_URL dans .env
# Exemple: DATABASE_URL=postgres://django:django@localhost:5432/django_dev

if not os.getenv("DATABASE_URL"):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",  # noqa: F405
        }
    }

# Cache en memoire (pas de Redis requis en dev)
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "unique-snowflake",
    }
}

# Email backend console for development
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Development tools
INSTALLED_APPS += [  # noqa: F405
    "django_extensions",
    # 'debug_toolbar',  # Uncomment after installing django-debug-toolbar
]

# Internal IPs for debug toolbar
INTERNAL_IPS = [
    "127.0.0.1",
    "localhost",
]

# CORS permissive in development
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOW_CREDENTIALS = True

# Disable HTTPS redirect in development
SECURE_SSL_REDIRECT = False

# Logging
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "{levelname} {asctime} {module} {message}",
            "style": "{",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "INFO",
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": "INFO",
            "propagate": False,
        },
        "django.request": {
            "handlers": ["console"],
            "level": "DEBUG",
            "propagate": False,
        },
        "apps": {
            "handlers": ["console"],
            "level": "DEBUG",
            "propagate": False,
        },
    },
}

# Cache - Dummy cache (no caching) for development
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.dummy.DummyCache",
    }
}
