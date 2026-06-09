#!/usr/bin/env python
# manage.py — Point d'entrée en ligne de commande pour ce projet Django.
# Utilisé pour lancer le serveur, appliquer les migrations, créer des superutilisateurs, etc.
# Exemple : python manage.py runserver

import os
import sys


def main():
    # Définit le fichier de configuration Django à utiliser
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'banque_films.settings')
    try:
        # Importation de la fonction qui exécute les commandes Django
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Si Django n'est pas installé, on lève une erreur claire
        raise ImportError("Django introuvable. Installez-le avec : pip install django") from exc
    # Lance la commande passée en argument (ex: runserver, migrate...)
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
