# films/models.py — Définition de la structure de la base de données.
# Chaque classe héritant de models.Model correspond à une table en BDD.

from django.db import models
from django.contrib.auth.models import AbstractUser


# ─── Modèle Utilisateur ───────────────────────────────────────────────────────

class Personne(AbstractUser):
    """
    Utilisateur du site. Étend le modèle User de Django avec un champ "type"
    pour distinguer les amateurs des professionnels.
    Remplace le User par défaut via AUTH_USER_MODEL dans settings.py.
    """
    TYPE_CHOICES = [
        ('professionnel', 'Professionnel'),
        ('amateur', 'Amateur'),
    ]
    # Type de compte : détermine les droits d'accès (pro peut créer des films)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='amateur')

    class Meta:
        verbose_name = 'Personne'
        verbose_name_plural = 'Personnes'

    def __str__(self):
        return self.username


# ─── Catégorie ────────────────────────────────────────────────────────────────

class Categorie(models.Model):
    """Genre cinématographique (Action, Comédie, Drame…)."""
    nom = models.CharField(max_length=100, verbose_name='Nom')
    descriptif = models.TextField(blank=True, verbose_name='Descriptif')

    class Meta:
        verbose_name = 'Catégorie'
        verbose_name_plural = 'Catégories'
        ordering = ['nom']   # Tri alphabétique par défaut

    def __str__(self):
        return self.nom


# ─── Acteur ───────────────────────────────────────────────────────────────────

class Acteur(models.Model):
    """Comédien pouvant apparaître dans plusieurs films (via Casting)."""
    nom = models.CharField(max_length=100, verbose_name='Nom')
    prenom = models.CharField(max_length=100, verbose_name='Prénom')
    age = models.IntegerField(null=True, blank=True, verbose_name='Âge')
    # upload_to définit le sous-dossier dans MEDIA_ROOT
    photo = models.ImageField(upload_to='acteurs/', null=True, blank=True, verbose_name='Photo')

    class Meta:
        verbose_name = 'Acteur'
        verbose_name_plural = 'Acteurs'
        ordering = ['nom', 'prenom']

    def __str__(self):
        return f"{self.prenom} {self.nom}"


# ─── Film ─────────────────────────────────────────────────────────────────────

class Film(models.Model):
    """
    Modèle central de l'application.
    Lié à Categorie (FK), à Acteur (M2M via Casting) et à Commentaire (FK inverse).
    """
    titre = models.CharField(max_length=200, verbose_name='Titre')
    annee_sortie = models.IntegerField(null=True, blank=True, verbose_name='Année de sortie')
    affiche = models.ImageField(upload_to='affiches/', null=True, blank=True, verbose_name='Affiche')
    realisateur = models.CharField(max_length=100, blank=True, verbose_name='Réalisateur')

    # Si la catégorie est supprimée, la référence devient NULL (SET_NULL)
    categorie = models.ForeignKey(
        Categorie, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name='Catégorie', related_name='films'
    )

    # Relation Many-to-Many avec Acteur, gérée via la table intermédiaire Casting
    acteurs = models.ManyToManyField(Acteur, through='Casting', blank=True, verbose_name='Acteurs')

    class Meta:
        verbose_name = 'Film'
        verbose_name_plural = 'Films'
        ordering = ['-annee_sortie', 'titre']   # Films les plus récents en premier

    def __str__(self):
        return self.titre

    def moyenne_notes(self):
        """Calcule la note moyenne globale sur 10 (toutes personnes confondues)."""
        commentaires = list(self.commentaires.all())
        if not commentaires:
            return None
        return round(sum(c.note for c in commentaires) / len(commentaires), 1)

    def moyenne_par_type(self, type_personne):
        """Calcule la note moyenne filtrée par type de personne ('professionnel' ou 'amateur')."""
        commentaires = list(self.commentaires.filter(personne__type=type_personne))
        if not commentaires:
            return None
        return round(sum(c.note for c in commentaires) / len(commentaires), 1)

    def meilleur_commentaire(self):
        """Retourne le commentaire avec la note la plus haute (le plus récent en cas d'égalité)."""
        return self.commentaires.order_by('-note', '-date').first()

    def pire_commentaire(self):
        """Retourne le commentaire avec la note la plus basse (le plus récent en cas d'égalité)."""
        return self.commentaires.order_by('note', '-date').first()


# ─── Casting (table de jonction Film ↔ Acteur) ───────────────────────────────

class Casting(models.Model):
    """
    Table intermédiaire entre Film et Acteur.
    unique_together empêche d'ajouter deux fois le même acteur au même film.
    """
    film = models.ForeignKey(Film, on_delete=models.CASCADE, verbose_name='Film')
    acteur = models.ForeignKey(Acteur, on_delete=models.CASCADE, verbose_name='Acteur')

    class Meta:
        unique_together = ('film', 'acteur')   # Contrainte d'unicité
        verbose_name = 'Casting'
        verbose_name_plural = 'Castings'

    def __str__(self):
        return f"{self.acteur} dans {self.film}"


# ─── Commentaire ──────────────────────────────────────────────────────────────

class Commentaire(models.Model):
    """Avis d'un utilisateur sur un film, avec une note de 1 à 10."""
    # Génère les choix 1/10, 2/10, ..., 10/10
    NOTE_CHOICES = [(i, f"{i}/10") for i in range(1, 11)]

    # Si le film est supprimé, tous ses commentaires le sont aussi (CASCADE)
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name='commentaires', verbose_name='Film')
    # Si l'utilisateur est supprimé, ses commentaires le sont aussi (CASCADE)
    personne = models.ForeignKey(Personne, on_delete=models.CASCADE, verbose_name='Personne')
    note = models.IntegerField(choices=NOTE_CHOICES, verbose_name='Note')
    commentaire = models.TextField(verbose_name='Commentaire')
    # auto_now_add : date remplie automatiquement à la création, non modifiable
    date = models.DateTimeField(auto_now_add=True, verbose_name='Date')

    class Meta:
        verbose_name = 'Commentaire'
        verbose_name_plural = 'Commentaires'
        ordering = ['-date']   # Commentaires les plus récents en premier

    def __str__(self):
        return f"{self.personne.username} — {self.film.titre} ({self.note}/10)"
