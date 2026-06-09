# films/forms.py — Formulaires Django de l'application.
# Chaque classe Form/ModelForm correspond à un formulaire HTML.
# Les ModelForm génèrent automatiquement les champs à partir d'un modèle.

from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Personne, Categorie, Film, Acteur, Commentaire


# ─── Authentification ─────────────────────────────────────────────────────────

class InscriptionForm(UserCreationForm):
    """
    Formulaire d'inscription. Étend UserCreationForm (gère déjà password1/password2)
    en ajoutant le champ email et le type de compte.
    """
    email = forms.EmailField(required=True, label='Email')

    class Meta:
        model = Personne
        fields = ('username', 'first_name', 'last_name', 'email', 'type', 'password1', 'password2')
        labels = {
            'username': 'Pseudo',
            'first_name': 'Prénom',
            'last_name': 'Nom',
            'type': 'Type de compte',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ajoute la classe Bootstrap form-control à tous les champs
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
        # Le champ "type" est un <select>, il doit avoir form-select (pas form-control)
        self.fields['type'].widget.attrs['class'] = 'form-select'


class ConnexionForm(forms.Form):
    """Formulaire de connexion simple (pseudo + mot de passe)."""
    username = forms.CharField(label='Pseudo', widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='Mot de passe', widget=forms.PasswordInput(attrs={'class': 'form-control'}))


class PersonneUpdateForm(forms.ModelForm):
    """Formulaire de modification d'un utilisateur (réservé aux admins)."""
    class Meta:
        model = Personne
        fields = ('username', 'first_name', 'last_name', 'email', 'type', 'is_staff')
        labels = {
            'username': 'Pseudo',
            'first_name': 'Prénom',
            'last_name': 'Nom',
            'email': 'Email',
            'type': 'Type de compte',
            'is_staff': 'Administrateur',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name in ('type',):
                # <select> Bootstrap
                field.widget.attrs['class'] = 'form-select'
            elif name not in ('is_staff',):
                # is_staff est une checkbox, pas besoin de form-control
                field.widget.attrs['class'] = 'form-control'


# ─── Contenu ──────────────────────────────────────────────────────────────────

class CategorieForm(forms.ModelForm):
    """Formulaire de création/modification d'une catégorie."""
    class Meta:
        model = Categorie
        fields = '__all__'   # Tous les champs du modèle
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'descriptif': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class FilmForm(forms.ModelForm):
    """Formulaire de création/modification d'un film (sans la gestion du casting)."""
    class Meta:
        model = Film
        fields = ['titre', 'annee_sortie', 'affiche', 'realisateur', 'categorie']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            # min/max pour limiter les années saisies
            'annee_sortie': forms.NumberInput(attrs={'class': 'form-control', 'min': 1888, 'max': 2100}),
            'realisateur': forms.TextInput(attrs={'class': 'form-control'}),
            'categorie': forms.Select(attrs={'class': 'form-select'}),
            'affiche': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class ActeurForm(forms.ModelForm):
    """Formulaire de création/modification d'un acteur."""
    class Meta:
        model = Acteur
        fields = '__all__'
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 120}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class CommentaireForm(forms.ModelForm):
    """Formulaire pour laisser un avis sur un film (note + texte)."""
    class Meta:
        model = Commentaire
        fields = ['note', 'commentaire']   # film et personne sont remplis automatiquement dans la vue
        widgets = {
            'note': forms.Select(attrs={'class': 'form-select'}),
            'commentaire': forms.Textarea(attrs={
                'rows': 4,
                'class': 'form-control',
                'placeholder': 'Votre commentaire sur ce film...',
            }),
        }


class ImportFilmForm(forms.Form):
    """Formulaire d'import CSV pour ajouter des films en masse."""
    fichier = forms.FileField(
        label='Fichier CSV',
        # accept='.csv' limite la sélection aux fichiers CSV dans le navigateur
        widget=forms.ClearableFileInput(attrs={'class': 'form-control', 'accept': '.csv'}),
    )
