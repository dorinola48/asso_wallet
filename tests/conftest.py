# tests/conftest.py

import os
import sys
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool


# =========================================
# Ajouter la racine du projet
# =========================================
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT_DIR)

from app.main import app
from app.database import Base, get_db
from app.security import create_access_token, hash_password
from app import models


# =========================================
# Base SQLite mémoire partagée (FIX DEFINITIF)
# =========================================
engine = create_engine(
    "sqlite://",                    # ❗ IMPORTANT
    connect_args={"check_same_thread": False},
    poolclass=StaticPool            # ❗ PARTAGE LA MEME BDD
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# =========================================
# Fixture DB session
# =========================================
@pytest.fixture(scope="function")
def db_session():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    session = TestingSessionLocal()
    yield session
    session.close()


# =========================================
# Override FastAPI DB
# =========================================
@pytest.fixture(scope="function")
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    return TestClient(app)


# =========================================
# Fixtures Users
# =========================================
from app.security import hash_password

@pytest.fixture
def admin_user(db_session):
    user = models.User(
        username="admin",
        password_hash=hash_password("adminpass"),  # ✔️ correct
        role="admin",
        balance=0,
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user

@pytest.fixture
def normal_user(db_session):
    user = models.User(
        username="nolan",
        password_hash=hash_password("userpass"),   # ✔️ correct
        role="user",
        balance=0,
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user

@pytest.fixture
def admin_token(admin_user):
    return create_access_token(admin_user)

@pytest.fixture
def user_token(normal_user):
    return create_access_token(normal_user)
