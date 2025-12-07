# app/main.py

from fastapi import FastAPI

from .database import Base, engine
from . import models
from .routers import users, products, transactions, auth


app = FastAPI(
    title="Asso Wallet",
    description="Application de gestion de compte et de points pour l'association",
    version="0.1.0",
)

# Création des tables au démarrage (pour le développement)
Base.metadata.create_all(bind=engine)

# Inclusion des routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)
app.include_router(transactions.router)


@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l'Asso Wallet API 🚀"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
