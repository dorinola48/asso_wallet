# app/routers/auth.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas, models
from ..database import get_db
from ..security import verify_password, create_access_token, get_current_user

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


@router.post("/login", response_model=schemas.Token)
def login(
    login_in: schemas.LoginRequest,
    db: Session = Depends(get_db),
):
    """
    Connexion avec username + password.
    Retourne un token JWT si les identifiants sont valides.
    """
    user = db.query(models.User).filter(models.User.username == login_in.username).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiants invalides",
        )

    if not verify_password(login_in.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Identifiants invalides",
        )

    token = create_access_token(user)
    return {"access_token": token, "token_type": "bearer"}


@router.get("/me", response_model=schemas.UserPublic)
def read_me(current_user: models.User = Depends(get_current_user)):
    """
    Retourne les infos de l'utilisateur actuellement connecté.
    """
    return current_user
