#db ile baglanti
#bizim db projemizin icinde olusturulacak (ama ayri serverda olmasi lazimi normalde)

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = 'sqlite:///todoai_app.db'

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()   #Veritabanı tablolarını Python class’larıyla tanımlayabilmen için bir temel sınıf (base class) oluşturur.


