from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import Annotated
from database import SessionLocal, engine
from models import User
from passlib.context import CryptContext

from routers.todo import db_dependency

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]

class UserRequest(BaseModel):
    username: str
    password: str
    email: str
    first_name: str
    last_name: str

bcrypt_context = CryptContext(schemes=["bcrypt"],
                              deprecated="auto")

#post islemi yaptigimiz icin bunun bir rquestini olusturuyoruz
@router.post("/auth")
async def create_user(db: db_dependency ,user_request:UserRequest):
    #user = User(**user.dict()) gelen  bilgileri her zamanki gibi direkt boyle kaydetmiyoruz cunku aldigimiz parolayi sifrelememiz lazim
    user = User(
        username=user_request.username,
        email=user_request.email,
        first_name=user_request.first_name,
        last_name=user_request.last_name,
        is_active=True,
        hashed_password=bcrypt_context.hash(user_request.password)
    )
    db.add(user)
    db.commit()


