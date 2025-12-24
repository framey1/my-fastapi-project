from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session
from database import engine, SessionLocal, Base
from models import TodoItem
from schemas import TodoCreate, TodoResponse

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ToDo Service")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/items", response_model=TodoResponse)
def create_item(item: TodoCreate):
    db = next(get_db())
    db_item = TodoItem(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.get("/items", response_model=list[TodoResponse])
def get_items():
    db = next(get_db())
    return db.query(TodoItem).all()

@app.get("/items/{item_id}", response_model=TodoResponse)
def get_item(item_id: int):
    db = next(get_db())
    item = db.get(TodoItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.put("/items/{item_id}", response_model=TodoResponse)
def update_item(item_id: int, item: TodoCreate):
    db = next(get_db())
    db_item = db.get(TodoItem, item_id)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    for key, value in item.dict().items():
        setattr(db_item, key, value)
    db.commit()
    return db_item

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    db = next(get_db())
    item = db.get(TodoItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(item)
    db.commit()
    return {"status": "deleted"}
