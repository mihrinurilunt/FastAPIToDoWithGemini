from fastapi import FastAPI, Depends, Path, HTTPException, status
from pydantic import BaseModel,Field
from starlette.status import HTTP_404_NOT_FOUND

from models import Base, ToDo
from database import engine, SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
from routers.auth import router as auth_router
from routers.todo import router as todo_router
app = FastAPI()
app.include_router(auth_router)
app.include_router(todo_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

Base.metadata.create_all(bind=engine)   #bu satir database.py dosyasindaki urlyi calistirir ve db olusturur

