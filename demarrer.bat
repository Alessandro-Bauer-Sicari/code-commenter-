@echo off
REM ================================================================
REM demarrer.bat — Script de lancement rapide du serveur (Windows)
REM Double-cliquer sur ce fichier lance le site automatiquement.
REM ================================================================

REM @echo off : masque l'affichage des commandes elles-memes dans la console

REM Affiche une jolie banniere
echo ======================================
echo    CineBase - Lancement du serveur
echo ======================================

REM cd /d "%~dp0" : se place dans le dossier du script
REM   %~dp0 = chemin (Drive + Path) du fichier .bat courant
REM   /d    = autorise le changement de lecteur (C:, D:...) si necessaire
cd /d "%~dp0"

REM Lance le serveur de developpement Django (par defaut sur http://127.0.0.1:8000)
python manage.py runserver

REM pause : garde la fenetre ouverte a la fin pour voir les messages/erreurs
pause
