# app/routers/products.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas
from ..database import get_db
from ..security import get_current_admin_user
from .. import models


router = APIRouter(
    prefix="/products",
    tags=["products"],
)


# ---------------------------
# CREATE PRODUCT (Admin)
# ---------------------------
@router.post("/", response_model=schemas.ProductPublic, status_code=status.HTTP_201_CREATED)
def create_product(
    product_in: schemas.ProductCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user),
):
    """
    Créer un produit (boisson, snack, etc.).
    Réservé aux admins.
    """
    product = models.Product(
        name=product_in.name,
        price=product_in.price,
        active=product_in.active,
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


# ---------------------------
# LIST ALL PRODUCTS
# ---------------------------
@router.get("/", response_model=list[schemas.ProductPublic])
def list_all_products(db: Session = Depends(get_db)):
    """
    Lister TOUS les produits (actifs + inactifs).
    """
    return db.query(models.Product).all()


# ---------------------------
# LIST ONLY ACTIVE PRODUCTS
# ---------------------------
@router.get("/active", response_model=list[schemas.ProductPublic])
def list_active_products(db: Session = Depends(get_db)):
    """
    Lister uniquement les produits actifs.
    """
    return db.query(models.Product).filter(models.Product.active == True).all()


# ---------------------------
# PATCH - ACTIVATE / DEACTIVATE PRODUCT (Admin)
# ---------------------------
@router.patch("/{product_id}", response_model=schemas.ProductPublic)
def update_product_active(
    product_id: int,
    update: schemas.ProductUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user)
):
    """
    Activer ou désactiver un produit.
    Réservé aux admins.
    """
    product = db.query(models.Product).filter_by(id=product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    product.active = update.active
    db.commit()
    db.refresh(product)

    return product
