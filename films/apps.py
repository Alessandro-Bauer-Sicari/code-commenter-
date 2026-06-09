# films/apps.py — Configuration de l'application Django "films".
# Ce fichier est automatiquement détecté par Django pour enregistrer l'app.

from django.apps import AppConfig


class FilmsConfig(AppConfig):
    # Type de clé primaire utilisé par défaut pour les modèles de cette app
    default_auto_field = 'django.db.models.BigAutoField'

    # Nom technique de l'application (doit correspondre au nom du dossier)
    name = 'films'

    # Nom lisible affiché dans l'interface d'administration Django
    verbose_name = 'Banque de Films'
