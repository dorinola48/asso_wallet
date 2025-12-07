# app/routers/users.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas, crud
from ..database import get_db
from ..security import get_current_user, get_current_admin_user
from .. import models

router = APIRouter(
    prefix="/users",
    tags=["users"],
)


# -----------------------------
#   CREATE USER
# -----------------------------
@router.post("/", response_model=schemas.UserPublic, status_code=status.HTTP_201_CREATED)
def create_user(
    user_in: schemas.UserCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user),   # 🔐 admin only
):
    """
    Créer un utilisateur.
    Réservé aux admins.
    """

    existing = crud.get_user_by_username(db, user_in.username)
    if existing:
        raise HTTPException(
            status_code=409,  # 🔥 code correct : CONFLICT
            detail="Username already taken",
        )

    user = crud.create_user(db, user_in)
    return user


# -----------------------------
#   LIST USERS
# -----------------------------
@router.get("/", response_model=list[schemas.UserPublic])
def list_users(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user),  # 🔐 admin only
):
    """
    Lister tous les utilisateurs.
    Réservé aux admins.
    """
    users = crud.get_users(db)
    return users


# -----------------------------
#   GET USER BY ID
# -----------------------------
@router.get("/{user_id}", response_model=schemas.UserPublic)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_admin_user),  # 🔐 admin only
):
    """
    Récupérer un utilisateur par ID.
    """
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# -----------------------------
#   USER BALANCE
# -----------------------------
@router.get("/{user_id}/balance", response_model=schemas.UserBalancePublic)
def get_user_balance(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),  # 🔐 any logged user
):
    """
    Récupérer le solde d'un utilisateur.
    Accessible par :
    - l'utilisateur lui-même
    - un admin
    """
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "user_id": user.id,
        "username": user.username,
        "balance": user.balance
    }
