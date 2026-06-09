-- ================================================================
-- CinéBase — Schéma relationnel SQL (SAÉ RT3)
-- ================================================================
-- Ce fichier décrit la structure "pure SQL" de la base de données.
-- NOTE : avec Django, les tables sont en réalité générées automatiquement
-- par les migrations (voir films/migrations/). Ce fichier sert de
-- documentation / référence du modèle relationnel attendu.
--
-- Rappels de syntaxe SQL :
--   PRIMARY KEY      = clé primaire (identifiant unique de la ligne)
--   AUTO_INCREMENT   = valeur auto-incrémentée (1, 2, 3...) à chaque insertion
--   FOREIGN KEY      = clé étrangère (référence vers une autre table)
--   NOT NULL         = le champ est obligatoire
--   UNIQUE           = la valeur doit être unique dans la table
-- ================================================================


-- Table des catégories (genres de films)
CREATE TABLE categorie (
    id_categorie    INT PRIMARY KEY AUTO_INCREMENT,  -- Identifiant unique
    nom             VARCHAR(100) NOT NULL,           -- Nom du genre (obligatoire)
    descriptif      TEXT                             -- Description longue (optionnelle)
);


-- Table des films
CREATE TABLE film (
    id_film         INT PRIMARY KEY AUTO_INCREMENT,
    titre           VARCHAR(255) NOT NULL,           -- Titre du film (obligatoire)
    annee_sortie    INT,                             -- Année de sortie
    affiche         VARCHAR(255),                    -- Chemin/URL de l'affiche
    realisateur     VARCHAR(255),
    id_categorie    INT,                             -- Clé étrangère vers categorie
    FOREIGN KEY (id_categorie) REFERENCES categorie(id_categorie)
);


-- Table des acteurs
CREATE TABLE acteur (
    id_acteur       INT PRIMARY KEY AUTO_INCREMENT,
    nom             VARCHAR(100) NOT NULL,
    prenom          VARCHAR(100) NOT NULL,
    age             INT,
    photo           VARCHAR(255)                     -- Chemin/URL de la photo
);


-- Table de liaison film <-> acteur (relation Many-to-Many)
-- Un film a plusieurs acteurs, un acteur joue dans plusieurs films.
CREATE TABLE film_acteur (
    id_film         INT,
    id_acteur       INT,
    -- Clé primaire composée : empêche d'associer 2x le même acteur au même film
    PRIMARY KEY (id_film, id_acteur),
    FOREIGN KEY (id_film)   REFERENCES film(id_film),
    FOREIGN KEY (id_acteur) REFERENCES acteur(id_acteur)
);


-- Table des utilisateurs
CREATE TABLE personne (
    id_personne     INT PRIMARY KEY AUTO_INCREMENT,
    pseudo          VARCHAR(150) NOT NULL UNIQUE,    -- Identifiant de connexion (unique)
    nom_prenom      VARCHAR(255),
    mail            VARCHAR(255) NOT NULL UNIQUE,    -- Email unique
    mot_de_passe    VARCHAR(255) NOT NULL,           -- Mot de passe (haché en pratique)
    type            VARCHAR(20) NOT NULL             -- 'professionnel' ou 'amateur'
);


-- Table des commentaires / notes
CREATE TABLE commentaire (
    id_commentaire  INT PRIMARY KEY AUTO_INCREMENT,
    id_film         INT NOT NULL,                    -- Film noté (obligatoire)
    id_personne     INT NOT NULL,                    -- Auteur du commentaire (obligatoire)
    note            INT NOT NULL CHECK (note BETWEEN 1 AND 10),  -- Note contrôlée entre 1 et 10
    commentaire     TEXT,
    date_commentaire DATETIME DEFAULT CURRENT_TIMESTAMP,  -- Date auto = maintenant
    FOREIGN KEY (id_film)     REFERENCES film(id_film),
    FOREIGN KEY (id_personne) REFERENCES personne(id_personne)
);
