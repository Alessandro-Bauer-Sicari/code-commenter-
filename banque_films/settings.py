# banque_films/settings.py — Configuration centrale du projet Django.
# Contient tous les réglages : base de données, applications installées,
# fichiers statiques, authentification, langue, etc.

from pathlib import Path

# Répertoire racine du projet (dossier contenant manage.py)
BASE_DIR = Path(__file__).resolve().parent.parent

# Clé secrète utilisée pour signer les sessions et les tokens CSRF.
# À ne jamais partager en production ni mettre dans un dépôt public.
SECRET_KEY = 'django-insecure-cinebase-sae-iut-rt-2024-banque-films'

# Mode debug : affiche les erreurs détaillées. À désactiver en production.
DEBUG = True

# Liste des domaines autorisés à servir ce site ('*' = tous les hôtes)
ALLOWED_HOSTS = ['*']

# Applications Django activées dans ce projet
INSTALLED_APPS = [
    'django.contrib.admin',        # Interface d'administration
    'django.contrib.auth',         # Système d'authentification
    'django.contrib.contenttypes', # Framework de types de contenu
    'django.contrib.sessions',     # Gestion des sessions utilisateur
    'django.contrib.messages',     # Système de messages flash
    'django.contrib.staticfiles',  # Gestion des fichiers statiques
    'films',                       # Notre application principale
]

# Middlewares : composants qui traitent chaque requête/réponse dans l'ordre
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',           # Sécurité HTTP
    'django.contrib.sessions.middleware.SessionMiddleware',    # Sessions
    'django.middleware.common.CommonMiddleware',               # Redirections communes
    'django.middleware.csrf.CsrfViewMiddleware',               # Protection CSRF
    'django.contrib.auth.middleware.AuthenticationMiddleware', # Authentification
    'django.contrib.messages.middleware.MessageMiddleware',    # Messages flash
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Protection clickjacking
]

# Fichier qui définit les URLs racines du projet
ROOT_URLCONF = 'banque_films.urls'

# Configuration du moteur de templates Django
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],           # Dossiers de templates supplémentaires (vide ici)
        'APP_DIRS': True,     # Cherche automatiquement dans les dossiers templates/ des apps
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',   # Accès à request dans les templates
                'django.contrib.auth.context_processors.auth',  # Accès à user dans les templates
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Application WSGI pour le déploiement
WSGI_APPLICATION = 'banque_films.wsgi.application'

# Configuration de la base de données MySQL hébergée sur le serveur IUT
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',  # Moteur MySQL
        'NAME': 'cinebase_db',                 # Nom de la base
        'USER': 'cinebase_user',               # Utilisateur MySQL
        'PASSWORD': 'motdepasseSAE',           # Mot de passe
        'HOST': '10.128.233.128',              # Adresse IP du serveur de BDD
        'PORT': '3306',                        # Port MySQL par défaut
    }
}

# Modèle utilisateur personnalisé (remplace le User Django par défaut)
AUTH_USER_MODEL = 'films.Personne'

# Validateurs de mot de passe : règles de sécurité appliquées à l'inscription
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Langue et fuseau horaire
LANGUAGE_CODE = 'fr-fr'       # Interface en français
TIME_ZONE = 'Europe/Paris'    # Heure de Paris
USE_I18N = True               # Active l'internationalisation
USE_TZ = True                 # Stocke les dates en UTC dans la BDD

# Fichiers statiques (CSS, JS, images de l'interface)
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']  # Dossier source des statiques en développement
STATIC_ROOT = BASE_DIR / 'staticfiles'   # Dossier de collecte pour la production

# Fichiers médias (images uploadées : affiches, photos d'acteurs)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'          # Dossier de stockage des médias

# Type de clé primaire par défaut pour les nouveaux modèles
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# URLs de redirection pour l'authentification
LOGIN_URL = '/login/'          # Page de connexion
LOGIN_REDIRECT_URL = '/'       # Après connexion réussie → accueil
LOGOUT_REDIRECT_URL = '/'      # Après déconnexion → accueil

# Mapping des niveaux de messages Django vers les classes CSS Bootstrap
MESSAGE_TAGS = {
    10: 'debug',
    20: 'info',
    25: 'success',
    30: 'warning',
    40: 'danger',
}
