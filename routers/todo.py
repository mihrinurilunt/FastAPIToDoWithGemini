from fastapi import APIRouter, Depends, Path, HTTPException, status
from pydantic import BaseModel,Field
from starlette.status import HTTP_404_NOT_FOUND
from models import Base, ToDo
from database import engine, SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session

router = APIRouter(
    prefix="/todos",
    tags=["To Do"],
)

class ToDoRequest(BaseModel):
    title:str = Field(min_length=3)
    description:str = Field(max_length=100)
    priority:int = Field(gt=0, lt=6 )
    completed:bool = Field(default=False)


#SessionLocal'i kullanarak veritabani ile baglanti kuruyoruz
#bu fonksiyon bize db'yi verir
#bundan sonraki tum endpointler (db'den veri okuma gibi) bu fonksiyona **depend** eder.
def get_db():
    db = SessionLocal()
    try:
        yield db        #yield return gibi return bir deger dondurur
    finally:
        db.close()      #gercek bir uygulamada bin kisi uygulamaya giriyor session aciyor db ile baglanti kuruyor
                        #eger biz bu baglantiyi kapamsak bir sure session sayisini asariz ve sistem coker


db_dependency = Annotated[Session, Depends(get_db)]

@router.get("/get_all")
async def get_all(db: db_dependency):
    return db.query(ToDo).all()

@router.get("/get_by_id/{todo_id}")
async def get_by_id(db: db_dependency, todo_id: int =Path(gt=0)):
   response = db.query(ToDo).filter(ToDo.id == todo_id).first()
   if response is not None:
       return response
   raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="id not found")


#post methodunu olusturmadan once yukarida kendimize has bir **request sinifi** olusturmaliyiz
@router.post("/create",status_code=status.HTTP_201_CREATED)
async def create(db: db_dependency, to_do_request : ToDoRequest):
    todo = ToDo(**to_do_request.dict())
    db.add(todo)
    db.commit()


@router.put("/update_todo/{todo_id}")
async def update(db: db_dependency,
                      todo_update_request : ToDoRequest,
                      todo_id: int = Path(gt=0)):
    todo = db.query(ToDo).filter(ToDo.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="todo not found")

    todo.title = todo_update_request.title
    todo.description = todo_update_request.description
    todo.priority = todo_update_request.priority
    todo.completed = todo_update_request.completed

    db.add(todo)
    db.commit()


@router.delete("/delete_todo/{todo_id}")
async def delete(db: db_dependency,todo_id: int = Path(gt=0)):
    todo = db.query(ToDo).filter(ToDo.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND)
    db.delete(todo)
    db.commit()


