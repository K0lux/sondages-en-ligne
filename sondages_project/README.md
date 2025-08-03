# Sondages en Ligne

Une application web complète de création et de gestion de sondages en ligne, développée avec Django.

## 📋 Fonctionnalités

### Utilisateurs
- Inscription et authentification des utilisateurs
- Tableau de bord personnel

### Sondages
- Création de sondages avec options multiples
- Édition et suppression des sondages
- Partage public des sondages
- Vote anonyme ou authentifié
- Affichage des résultats en temps réel

### Options avancées
- Limitation des votes par utilisateur
- Mode de vote unique ou multiple

## 🛠️ Technologies utilisées

### Backend
- Python 3.12
- Django 5.2
- PostgreSQL (base de données)

### Frontend
- HTML5, CSS3
- JavaScript
### Développement
- Git (gestion de version)


## 🚀 Installation

### Prérequis
- Python 3.12
- PostgreSQL
- pip (gestionnaire de paquets Python)
- Git

### Configuration

1. Cloner le dépôt :
   ```bash
   git clone https://github.com/K0lux/sondages-en-ligne.git
   cd sondages-en-ligne


Structure du projet

sondages_project/
├── accounts/            # Gestion des utilisateurs
├── sondages/            # Application principale des sondages
│   ├── migrations/      # Fichiers de migration
│   ├── static/          # Fichiers statiques
│   ├── templates/       # Templates HTML
│   ├── admin.py         # Configuration de l'admin
│   ├── models.py        # Modèles de données
│   ├── urls.py         # URLs de l'application
│   └── views.py        # Vues de l'application
├── sondages_project/    # Configuration du projet
│   ├── settings/        # Fichiers de configuration
│   ├── urls.py         # URLs principaux
│   └── wsgi.py         # Configuration WSGI
├── .env.example        # Exemple de variables d'environnement
├── manage.py           # Utilitaire Django
└── requirements.txt    # Dépendances du projet


- python -m venv venv
- source venv/bin/activate  # Sur Windows: venv\Scripts\activate