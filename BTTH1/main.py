from fastapi import FastAPI, Depends, Request
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from schemas import CreateDish, UpdateDish
import services
from exceptions import exception

app = FastAPI()

exception(app)

Base.metadata.create_all(bind=engine)

@app.post("/menu-items")
def create_item_endpoint(menu_item: CreateDish, request: Request, db: Session = Depends(get_db)):
    return services.create_menu_item(db=db, new_menu_item=menu_item, request=request)

@app.get("/menu-items")
def get_items_endpoint(request: Request, db: Session = Depends(get_db)):
    return services.get_menu_items(db=db, request=request)

@app.get("/menu-items/{item_id}")
def get_item_by_id_endpoint(item_id: int, request: Request, db: Session = Depends(get_db)):
    return services.get_menu_item_by_id(db=db, id=item_id, request=request)
    
@app.put("/menu-items/{item_id}")
def update_item_endpoint(item_id: int, update_menu_item: UpdateDish, request: Request, db: Session = Depends(get_db)):
    return services.update_menu_item_by_id(db=db, id=item_id, update_menu_item=update_menu_item, request=request)

@app.delete("/menu-items/{item_id}")
def delete_item_endpoint(item_id: int, request: Request, db: Session = Depends(get_db)):
    return services.delete_menu_item_by_id(db=db, id=item_id, request=request)