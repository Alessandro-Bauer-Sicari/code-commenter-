# Guide d'apprentissage — Projet CinéBase (Django)

Ce dossier `temp` contient une copie **entièrement commentée** du projet, faite pour apprendre.
Aucune modification n'a été faite sur GitHub.

## Comment lire le projet (ordre conseillé)

1. **`banque_films/settings.py`** — La configuration. Comprendre les apps installées, la BDD, les chemins.
2. **`films/models.py`** — Le cœur : la structure des données (tables). À maîtriser en premier.
3. **`banque_films/urls.py`** puis **`films/urls.py`** — Le routage : quelle URL appelle quelle vue.
4. **`films/views.py`** — La logique : ce qui se passe quand on visite une page.
5. **`films/forms.py`** — Les formulaires (saisie de données).
6. **`films/templates/films/base.html`** — Le gabarit parent (HTML commun).
7. Les autres **templates** — chacun étend `base.html`.
8. **`films/admin.py`** — L'interface d'administration auto-générée.

## Le schéma MVC/MVT de Django

```
Navigateur  →  urls.py  →  views.py  →  models.py (BDD)
                                ↓
                          templates (.html)  →  page renvoyée
```

- **Model** (`models.py`)   : les données
- **View** (`views.py`)     : la logique
- **Template** (`.html`)    : l'affichage

## Concepts clés à retenir

| Concept | Où le voir | À quoi ça sert |
|---|---|---|
| Modèle / champ | `models.py` | Définir une table et ses colonnes |
| ForeignKey | `Film.categorie` | Relation "appartient à" (1 à N) |
| ManyToMany / through | `Film.acteurs` via `Casting` | Relation N à N |
| Vue (fonction) | `views.py` | Traite une requête, renvoie une page |
| Décorateur | `@pro_required` | Contrôler l'accès à une vue |
| Template inheritance | `{% extends %}` / `{% block %}` | Réutiliser une mise en page |
| CSRF | `{% csrf_token %}` | Sécuriser les formulaires POST |
| Migration | `migrations/0001_initial.py` | Créer/modifier les tables |
| get_or_create | `populate_db.py` | Créer sans doublon |

## Lancer le projet

```bash
pip install -r requirements.txt   # installer Django + Pillow
python manage.py migrate          # créer les tables
python manage.py populate_db      # remplir avec des données de démo
python manage.py runserver        # lancer le serveur → http://127.0.0.1:8000
```
Compte admin de démo : **admin / admin123**

## Remarque technique

La vue `categorie_detail` (dans `views.py`) référence un template
`films/categories/detail.html` qui **n'existe pas** dans le projet original.
Cliquer sur le détail d'une catégorie provoquerait donc une erreur
`TemplateDoesNotExist`. C'est un bon exercice : créer ce template manquant !
