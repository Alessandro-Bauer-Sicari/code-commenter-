# banque_films/urls.py — Routage principal du projet Django.
# Ce fichier regroupe toutes les URLs de l'application et gère aussi
# la diffusion des fichiers médias (images) en développement.

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Interface d'administration Django accessible via /admin/
    path('admin/', admin.site.urls),

    # Toutes les URLs de l'application films (définie dans films/urls.py)
    path('', include('films.urls')),

# En développement uniquement : Django sert lui-même les fichiers médias uploadés
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
