# banque_films/wsgi.py — Configuration WSGI pour le déploiement en production.
# WSGI (Web Server Gateway Interface) est le standard Python pour communiquer
# entre un serveur web (Apache, Nginx) et l'application Django.

import os
from django.core.wsgi import get_wsgi_application

# Indique à Django quel fichier settings.py utiliser
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'banque_films.settings')

# Crée l'objet application WSGI que le serveur web appellera
application = get_wsgi_application()
