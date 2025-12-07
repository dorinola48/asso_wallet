# app/schemas.py

from datetime import datetime
from typing import Optional
from pydantic import BaseModel

# ---------- USERS ----------

class UserBase(BaseModel):
    username: str


class UserCreate(UserBase):
    password: str
    role: Optional[str] = "user"


class UserPublic(UserBase):
    id: int
    role: str
    balance: float

    model_config = {"from_attributes": True}


class LoginRequest(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    
class UserBalancePublic(BaseModel):
    user_id: int
    username: str
    balance: float

    model_config = {
        "from_attributes": True
    }


# ---------- PRODUCTS ----------

class ProductBase(BaseModel):
    name: str
    price: float


class ProductCreate(ProductBase):
    active: bool = True


class ProductPublic(ProductBase):
    id: int
    active: bool

    model_config = {"from_attributes": True}


class ProductUpdate(BaseModel):
    active: bool


# ---------- TRANSACTIONS ----------

# (1) Crédit simple
class TransactionCredit(BaseModel):
    user_id: int
    amount: float
    reason: Optional[str] = None


# (2) Achat d’un produit
class TransactionPurchase(BaseModel):
    user_id: int
    product_id: int


# (3) Débit libre
class TransactionCustom(BaseModel):
    user_id: int
    amount: float
    reason: Optional[str] = None


# Retour API
class TransactionPublic(BaseModel):
    id: int
    user_id: int
    amount: float
    type: str
    reason: Optional[str]
    product_id: Optional[int]
    created_at: datetime

    model_config = {"from_attributes": True}



