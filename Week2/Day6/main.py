from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base, Session 

# Logging
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# Exception Handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error("Unexpected Error: %s", exc)
    return JSONResponse(
        status_code= 500,
        content={"message": "Internal Server Error"}
    )   

#Creating Engine
DATABASE_URL = "sqlite:///./todos.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Creating Database Session
SessionLocal = sessionmaker(
    bind = engine,
    autocommit = False,
    autoflush = False
)

# Base Model
Base = declarative_base()

#Database Table
class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    completed = Column(Boolean, default=False)

Base.metadata.create_all(bind=engine)

#Pydantic Models
class TodoCreate(BaseModel):
    title: str 
    completed: bool = False

class TodoPatch(BaseModel):
    title: str | None = None
    completed: bool | None = None

# Database Dependency Injection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#Create
@app.post("/todos")
def create_todos(todo: TodoCreate, db: Session = Depends(get_db)):
    logger.info("Creating a New Todo")
    new_todo = Todo(**todo.model_dump())
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

# Get All
@app.get("/todos")
def get_all_todos(db: Session = Depends(get_db)):
    logger.info("Getting all Todos")
    return db.query(Todo).all()


# Get One
@app.get("/todos/{todo_id}")
def get_todos(todo_id: int, db: Session = Depends(get_db)):
    todo = db.get(Todo, todo_id)

    if todo is None:
        raise HTTPException(
            status_code=404,
            detail= "Todo Not Found"
        )
    return todo

# Using PUT
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, data : TodoCreate, db: Session = Depends(get_db)):
    logger.info("Updating Todo")
    todo = db.get(Todo, todo_id)

    if todo is None:
        raise HTTPException(
            status_code = 404,
            detail = "Todo Not Found"
        )
    todo.title = data.title
    todo.completed = data.completed
    
    db.commit()
    db.refresh(todo)
    return todo


# Using patch
@app.patch("/todos/{todo_id}")
def patch_todo(todo_id : int, data : TodoPatch, db : Session = Depends(get_db)):
    logger.info("Updating Requested Line")
    todo = db.get(Todo, todo_id)

    if todo is None:
        raise HTTPException(
            status_code = 404,
            detail = "Todo Not found"
        )
    
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo


# DELETE
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id : int, db : Session = Depends(get_db)):
    logger.info("Deleting Todo")
    todo = db.get(Todo, todo_id)

    if todo is None:
        raise HTTPException(
            status_code= 404,
            detail= "Todo Not Found"
        )
    db.delete(todo)
    db.commit()

    return("Todo Deleted Successfully")
