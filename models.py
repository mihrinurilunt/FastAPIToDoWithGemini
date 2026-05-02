#db de tutulacak tablolari yazacagiz kolonlari vs

from database import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey

#sql'deki tablolarimizi olusturuyoruz
class ToDo(Base):   #Python class
    __tablename__ = "todos"     #db tablosu
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String)
    description = Column(String)
    priority = Column(Integer)
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime)
    owner_id = Column(Integer, ForeignKey("users.id"))

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    email = Column(String,unique=True)
    username = Column(String,unique=True)
    first_name = Column(String)
    last_name = Column(String)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)