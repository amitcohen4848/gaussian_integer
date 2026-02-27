from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import SessionLocal
import crud.user_crud as user_crud

router = APIRouter(prefix="/users", tags=["Users"])

# dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

