Lien du dépôt GitHub : https://github.com/dorinola48/asso_wallet

# README — Asso Wallet API

## Présentation du projet

Durant l’année universitaire 2025-2026, j’ai occupé le poste de trésorier dans une association étudiante nommée **Le Kartel**.  
Dans ce contexte, nous avons mis en place un frigo associatif permettant aux membres d’acheter des boissons et snacks en autonomie.

Un problème important est rapidement apparu :  
un membre de confiance devait toujours être présent pour gérer les paiements manuellement. Le système dépendait donc totalement de la disponibilité des responsables.

Pour résoudre cela, j’ai créé **Asso Wallet**, une API permettant aux utilisateurs de gérer un **porte-monnaie virtuel** sécurisé.

## Fonctionnement général

- Un utilisateur demande à un administrateur de créditer son compte en points.
- Une fois crédité, il peut se débiter lui-même en achetant un produit.
- Par exemple : Jules demande 20 points → le trésorier valide → Jules peut ensuite acheter une boisson en autonomie.

## Fonctionnalités principales

- Gestion complète des utilisateurs  
- Rôles **user / admin**  
- Authentification sécurisée via **JWT**  
- Gestion des produits (CRUD + activation/désactivation)  
- Transactions (crédit, achat, historique)  
- Gestion stricte des erreurs HTTP  
- Suite de tests automatisés (Pytest)  
- Containerisation via **Docker** (API + base de données)  
- Script `seed.py` pour initialiser la base  

Ce projet a été développé dans le cadre d’un rendu pédagogique.

---

# Architecture du projet

asso_wallet/
│
├── app/
│ ├── main.py
│ ├── models.py
│ ├── schemas.py
│ ├── crud.py
│ ├── security.py
│ ├── database.py
│ ├── routers/
│ │ ├── auth.py
│ │ ├── users.py
│ │ ├── products.py
│ │ └── transactions.py
│ └── init.py
│
├── tests/
│ ├── conftest.py
│ ├── test_auth.py
│ ├── test_products.py
│ ├── test_transactions.py
│ └── test_users.py
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── seed.py


---

# Installation locale (sans Docker)
Cette méthode est utile si vous souhaitez lancer l’API directement avec Python, par exemple pour du développement local.
---

## 1. Cloner le projet
```bash
git clone https://github.com/TON_REPO/asso_wallet.git
cd asso_wallet

# 2. Créer l’environnement Python
Windows
python -m venv venv
venv\Scripts\activate

Linux / macOS
python3 -m venv venv
source venv/bin/activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer l’API FastAPI
uvicorn app.main:app --reload

L’API sera accessible ici :
 http://127.0.0.1:8000

Documentation interactive Swagger :
👉 http://127.0.0.1:8000/docs

# Lancement via Docker (recommandé)
Cette méthode lance automatiquement :
PostgreSQL (base de données)
l’API FastAPI
et configure toutes les variables d’environnement nécessaires.

# 1. Démarrer l’environnement Docker
docker-compose up --build

# L’API sera disponible à :

 http://localhost:8000


#2. Initialiser la base de données (optionnel)
Un script seed.py permet de remplir automatiquement :
un utilisateur admin,
des utilisateurs de test,
des produits par défaut.

# Pour l’exécuter :
docker exec -it asso_wallet_api python seed.py


# Documentation des routes

Authentification
POST /auth/login

Body :

{
  "username": "jules",
  "password": "secret"
}


Réponse :

{
  "access_token": "xxx.yyy.zzz",
  "token_type": "bearer"
}


# Utilisateurs — /users/

Méthode	Route	Rôle	Description
POST	/users/	admin	Créer un utilisateur
GET	/users/	admin	Lister les utilisateurs
GET	/users/{id}	admin	Détails d’un utilisateur
GET	/users/{id}/balance	user / admin	Voir un solde

# Produits — /products/

Méthode	Route	Rôle	Description
GET	/products/	public	Lister produits actifs
POST	/products/	admin	Ajouter un produit
PUT	/products/{id}/toggle	admin	Activer / désactiver

#Transactions — /transactions/

Méthode	Route	Rôle	Description
POST	/transactions/credit	admin	Créditer un utilisateur
POST	/transactions/purchase	user	Acheter un produit
GET	/transactions/history	user / admin	Historique

#Gestion des erreurs HTTP

Code	Signification
400	Requête invalide
401	Non authentifié
403	Accès interdit
404	Ressource inexistante
409	Conflit (ex. username déjà pris)


#Tests automatisés

# Exécuter tous les tests :
pytest -q

#Couverture des tests :
Login, tokens et erreurs d’authentification
Rôles et permissions
Création/listing des produits
Transactions (crédit, achat)
Restrictions et erreurs prévues
Tests d’intégration avec DB SQLite en mémoire

# Difficultés rencontrées
Différencier correctement 401 Unauthorized et 403 Forbidden
Configuration d’une base SQLite réinitialisée entre chaque test
Gestion du hashing des mots de passe
Structuration propre en routers et CRUD
Écriture d’une suite de tests fiable
S’assurer que les dépendances FastAPI utilisent bien la DB de test

# Améliorations possibles
Dans le cadre du projet scolaire, un front-end n’était pas demandé.
Cependant, pour un futur déploiement dans l’école, plusieurs évolutions sont prévues :
Front-end utilisateur (React / Vue / Svelte)
Connexion
Solde en temps réel
Liste des produits
Achat en un clic
Front-end administrateur
Gestion des utilisateurs
Gestion des produits
Historique global
Tableau de bord
Objectif final : un système 100 % autonome pour l’association.

# Sources & Remerciements
Ce projet a été réalisé grâce à :
La documentation FastAPI
SQLAlchemy
Pytest
Uvicorn
Docker
Ressources open-source
Une partie significative du développement a été réalisée avec l’aide de ChatGPT, notamment pour :
structurer l’architecture du projet
résoudre les bugs et erreurs complexes
concevoir les tests automatisés
améliorer la qualité et la lisibilité du code
rédiger et organiser le README