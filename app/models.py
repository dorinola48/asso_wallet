# app/models.py

from datetime import datetime
from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    Boolean,
    ForeignKey,
    DateTime,
)
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, func


from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    # On stocke le hash du mot de passe, pas le mot de passe en clair
    password_hash = Column(String, nullable=False)
    # "user" ou "admin"
    role = Column(String, default="user", nullable=False)
    # solde en points (ex : 100 = 10€ si tu veux faire 10 points = 1€)
    balance = Column(Integer, default=0, nullable=False)

    # relation avec les transactions
    transactions = relationship("Transaction", back_populates="user")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    price = Column(Float, nullable=False)  # prix en points
    active = Column(Boolean, default=True, nullable=False)

    transactions = relationship("Transaction", back_populates="product")


from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    amount = Column(Float, nullable=False)  # Positif = crédit, Négatif = achat/débit
    type = Column(String, nullable=False)  # "credit", "purchase", "custom"
    reason = Column(String, nullable=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=True)

    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)

    user = relationship("User", back_populates="transactions")
    product = relationship("Product", back_populates="transactions")

