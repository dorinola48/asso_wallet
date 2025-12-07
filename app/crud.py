# app/crud.py

from sqlalchemy.orm import Session

from . import models, schemas
from .security import hash_password


# ---------- USERS ----------

def get_user_by_username(db: Session, username: str) -> models.User | None:
    return db.query(models.User).filter(models.User.username == username).first()


def get_user(db: Session, user_id: int) -> models.User | None:
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()


def create_user(db: Session, user_in: schemas.UserCreate) -> models.User:
    # Hash du mot de passe
    password_hash = hash_password(user_in.password)

    db_user = models.User(
        username=user_in.username,
        password_hash=password_hash,
        role=user_in.role or "user",
        balance=0,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


# ---------- PRODUCTS ----------

def create_product(db: Session, product_in: schemas.ProductCreate) -> models.Product:
    db_product = models.Product(
        name=product_in.name,
        price=product_in.price,
        active=product_in.active,
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


def get_products(db: Session, only_active: bool = True):
    query = db.query(models.Product)
    if only_active:
        query = query.filter(models.Product.active == True)  # noqa: E712
    return query.all()


def get_product(db: Session, product_id: int) -> models.Product | None:
    return db.query(models.Product).filter(models.Product.id == product_id).first()


# ---------- TRANSACTIONS & BALANCE ----------
def create_credit_transaction(db: Session, tx: schemas.TransactionCredit):
    user = get_user(db, tx.user_id)
    if not user:
        raise ValueError("User not found")

    if tx.amount <= 0:
        raise ValueError("Amount must be positive")

    user.balance += tx.amount

    db_tx = models.Transaction(
        user_id=tx.user_id,
        type="credit",
        amount=tx.amount,
        reason=tx.reason,
        product_id=None
    )

    db.add(db_tx)
    db.add(user)
    db.commit()
    db.refresh(db_tx)

    return db_tx

def create_purchase_transaction(db: Session, tx: schemas.TransactionPurchase):
    user = get_user(db, tx.user_id)
    if not user:
        raise ValueError("User not found")

    product = get_product(db, tx.product_id)
    if not product:
        raise ValueError("Product not found")

    if user.balance < product.price:
        raise ValueError("Insufficient balance")

    # Débit automatique
    amount = -product.price
    user.balance += amount  # amount est négatif

    db_tx = models.Transaction(
        user_id=tx.user_id,
        type="purchase",
        amount=amount,
        reason=f"Achat: {product.name}",
        product_id=product.id,
    )

    db.add(db_tx)
    db.add(user)
    db.commit()
    db.refresh(db_tx)

    return db_tx

def create_custom_transaction(db: Session, tx: schemas.TransactionCustom):
    user = get_user(db, tx.user_id)
    if not user:
        raise ValueError("User not found")

    if tx.amount == 0:
        raise ValueError("Amount cannot be zero")

    user.balance += tx.amount

    db_tx = models.Transaction(
        user_id=tx.user_id,
        type="custom",
        amount=tx.amount,
        reason=tx.reason,
        product_id=None
    )

    db.add(db_tx)
    db.add(user)
    db.commit()
    db.refresh(db_tx)

    return db_tx


def get_user_transactions(db: Session, user_id: int):
    return (
        db.query(models.Transaction)
        .filter(models.Transaction.user_id == user_id)
        .order_by(models.Transaction.created_at.desc())
        .all()
    )

