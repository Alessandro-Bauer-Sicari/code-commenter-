# films/admin.py — Configuration de l'interface d'administration Django.
# Chaque classe admin personnalise l'affichage d'un modèle dans /admin/.

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Personne, Categorie, Film, Acteur, Casting, Commentaire


@admin.register(Personne)
class PersonneAdmin(UserAdmin):
    """Admin pour les utilisateurs. Ajoute le champ 'type' au formulaire UserAdmin existant."""
    # Ajoute une section "Type de compte" en bas du formulaire d'édition
    fieldsets = UserAdmin.fieldsets + (
        ('Type de compte', {'fields': ('type',)}),
    )
    # Colonnes affichées dans la liste des utilisateurs
    list_display = ('username', 'email', 'first_name', 'last_name', 'type', 'is_staff')
    # Filtres dans la barre latérale droite
    list_filter = ('type', 'is_staff', 'is_active')


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    """Admin pour les catégories de films."""
    list_display = ('nom', 'descriptif')
    search_fields = ('nom',)   # Barre de recherche sur le nom


class CastingInline(admin.TabularInline):
    """
    Inline : permet d'ajouter des acteurs directement depuis la fiche d'un film.
    Affichage en tableau (TabularInline).
    """
    model = Casting
    extra = 1   # Affiche 1 ligne vide par défaut pour ajouter un acteur


@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    """Admin pour les films. Inclut la gestion du casting directement sur la fiche film."""
    list_display = ('titre', 'realisateur', 'annee_sortie', 'categorie')
    list_filter = ('categorie', 'annee_sortie')
    search_fields = ('titre', 'realisateur')
    inlines = [CastingInline]   # Ajoute la section casting en bas du formulaire film


@admin.register(Acteur)
class ActeurAdmin(admin.ModelAdmin):
    """Admin pour les acteurs."""
    list_display = ('nom', 'prenom', 'age')
    search_fields = ('nom', 'prenom')


@admin.register(Casting)
class CastingAdmin(admin.ModelAdmin):
    """Admin pour les associations film-acteur (table de jonction)."""
    list_display = ('film', 'acteur')
    list_filter = ('film',)


@admin.register(Commentaire)
class CommentaireAdmin(admin.ModelAdmin):
    """Admin pour les commentaires et notes des utilisateurs."""
    list_display = ('film', 'personne', 'note', 'date')
    # Filtres par note (1-10) et par type d'utilisateur (pro/amateur)
    list_filter = ('note', 'personne__type')
    search_fields = ('film__titre', 'personne__username')
