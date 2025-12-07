# seed.py
"""
Script de remplissage initial de la base de données.
Compatible SQLite et PostgreSQL.
À lancer :
    python seed.py
OU dans Docker :
    docker exec -it asso_wallet_api python seed.py
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app import models, security


# ==========================================
# 1. Charger URL de la base (PostgreSQL ou SQLite)
# ==========================================
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./asso_wallet.db")

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ==========================================
# 2. Données par défaut
# ==========================================
DEFAULT_USERS = [
    {
        "username": "admin",
        "password": "admin",
        "role": "admin",
        "balance": 0,
    },
    {
        "username": "nolan",
        "password": "1234",
        "role": "user",
        "balance": 50,
    },
]

DEFAULT_PRODUCTS = [
    {"name": "Coca", "price": 2.0, "active": True},
    {"name": "RedBull", "price": 1.5, "active": True},
    {"name": "Champagne", "price": 100.0, "active": True},
    {"name": "IceTea", "price": 1.5, "active": False},
]

# ==========================================
# 3. Seed principal
# ==========================================
def seed():
    print("🔄 Initialisation de la base...")

    # Création des tables si absentes
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    # ----------- USERS -----------
    print("👤 Création des utilisateurs...")
    for u in DEFAULT_USERS:
        existing = db.query(models.User).filter(models.User.username == u["username"]).first()
        if existing:
            print(f"  ➤ Utilisateur déjà existant : {u['username']}")
            continue

        new_user = models.User(
            username=u["username"],
            password_hash=security.hash_password(u["password"]),
            role=u["role"],
            balance=u["balance"],
        )
        db.add(new_user)

    # ----------- PRODUCTS -----------
    print("🍹 Création des produits...")
    for p in DEFAULT_PRODUCTS:
        existing = db.query(models.Product).filter(models.Product.name == p["name"]).first()
        if existing:
            print(f"  ➤ Produit déjà existant : {p['name']}")
            continue

        new_product = models.Product(
            name=p["name"],
            price=p["price"],
            active=p["active"],
        )
        db.add(new_product)

    db.commit()
    db.close()

    print("\n🎉 Base initialisée avec succès !")


# ==========================================
# Exécution
# ==========================================
if __name__ == "__main__":
    seed()
