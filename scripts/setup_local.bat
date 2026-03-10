@echo off
echo ================================================
echo   Configuration Environnement Django Local
echo ================================================
echo.

REM Verifier si Python est installe
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python n'est pas installe ou pas dans PATH
    echo Installez Python 3.11+ depuis https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Creer environnement virtuel
if not exist ".venv" (
    echo [1/6] Creation environnement virtuel...
    python -m venv .venv
) else (
    echo [1/6] Environnement virtuel deja present
)

REM Activer environnement
echo [2/6] Activation environnement virtuel...
call .venv\Scripts\activate.bat

REM Installer dependances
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
