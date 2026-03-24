from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from typing import List
import os


#1. KONFIGURACJA BAZY DANYCH
#Pobieramy URL z dockerCompose, jeśli nie ma używany domyślnego
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:pass@db/todo_db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


#2 MODEL BAZY DAYCH (SQLAlchemy)
class TodoDB(Base):
    __tablename__ = "todos"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    completed = Column(Boolean, default=False)

#tworzymy tabele w bazie danych (jeśli nie istnieją)
Base.metadata.create_all(bind=engine)

#3. SCHEMAT DANYCH (Pydantic - dla FastAPI i Vue)
class TodoCreate(BaseModel):
    title: str
    completed: bool = False

class TodoResponse(TodoCreate):
    id: int
    class Config:
        from_attributes = True

#4. APLIKACJA I CORS
app = FastAPI()

#konfiguracja CORS (pozwala vue na dostęp do API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
#dependency - funkcja pomocnicza do sesji bazy danych
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#5. ENDPOINTY API(Logika biznesowa)

@app.get("/todos", response_model=List[TodoResponse])
def read_todos(db: Session = Depends(get_db)):
    """
    Pobiera wszystkie zadania z bazy danych.
    Zwraca listę zadań posortowaną według ID.
    """
    return db.query(TodoDB).all()

@app.post("/todos", response_model=TodoResponse)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    """
    Tworzy nowe zadanie w bazie danych.
    Przyjmuje tytuł i status, zwraca utworzony obiekt z ID.
    """
    new_todo = TodoDB(title=todo.title, completed=todo.completed)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo_update: TodoCreate, db: Session = Depends(get_db)):
    """
    Aktualizuje istniejące zadanie.
    Przyjmuje ID zadania oraz zaktualizowane dane (tytuł, status).
    Zwraca zaktualizowany obiekt.
    """
    db_todo = db.query(TodoDB).filter(TodoDB.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Zadanie nie istnieje")
    db_todo.title = todo_update.title
    db_todo.completed = todo_update.completed
    db.commit()
    db.refresh(db_todo)
    return db_todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    """
    Usuwa zadanie o podanym ID.
    Zwraca komunikat potwierdzający usunięcie.
    """
    todo = db.query(TodoDB).filter(TodoDB.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Zadanie nie istnieje")
    db.delete(todo)
    db.commit()
    return {"message": "Zadanie usunięte"}
