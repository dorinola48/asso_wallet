from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas, crud, models
from ..database import get_db
from ..security import get_current_user, get_current_admin_user

router = APIRouter(
    prefix="/transactions",
    tags=["transactions"]
)


# ------------------------
#       CREDIT
# ------------------------
@router.post("/credit", response_model=schemas.TransactionPublic, status_code=201)
def credit_user(
    tx: schemas.TransactionCredit,
    db: Session = Depends(get_db),
    admin: models.User = Depends(get_current_admin_user),
):
    """
    Crédite un utilisateur (admin seulement).
    """
    try:
        return crud.create_credit_transaction(db, tx)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ------------------------
#       PURCHASE
# ------------------------
@router.post("/purchase", response_model=schemas.TransactionPublic, status_code=201)
def purchase(
    tx: schemas.TransactionPurchase,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    """
    Achat d’un produit.
    """
    try:
        return crud.create_purchase_transaction(db, tx)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ------------------------
#       CUSTOM
# ------------------------
@router.post("/custom", response_model=schemas.TransactionPublic, status_code=201)
def custom_tx(
    tx: schemas.TransactionCustom,
    db: Session = Depends(get_db),
    admin: models.User = Depends(get_current_admin_user),
):
    """
    Transaction personnalisée (admin).
    Exemple : correction, bonus, etc.
    """
    try:
        return crud.create_custom_transaction(db, tx)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ------------------------
#   HISTORIQUE D’UN USER
# ------------------------
@router.get("/user/{user_id}", response_model=list[schemas.TransactionPublic])
def get_user_history(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    """
    Retourne l'historique des transactions d’un utilisateur.
    Admin → peut voir tout le monde
    User → peut voir seulement lui-même
    """
    # Sécurité : un user ne peut voir que ses propres transactions
    if current_user.role != "admin" and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")

    transactions = crud.get_user_transactions(db, user_id)
    return transactions
