from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from datetime import datetime
from fastapi.encoders import jsonable_encoder
from models import MenuItem
from fastapi import HTTPException, status, Request
from schemas import CreateDish, UpdateDish
from sqlalchemy.exc import IntegrityError

def create_response(statusCode=None, message=None, error=None, data=None, path=None):
    return JSONResponse(
        status_code=statusCode,
        content={
            "statusCode": statusCode,
            "message": message,
            "error": error,
            "data": jsonable_encoder(data),
            "path": path,
            "timestamp": datetime.now().isoformat() + "Z"
        }
    )

def create_menu_item(db: Session, new_menu_item: CreateDish, request: Request):
    try:
        db_item = MenuItem(**new_menu_item.model_dump())
        db.add(db_item)
        db.commit()
        db.refresh(db_item)
        return create_response(
            statusCode=status.HTTP_201_CREATED,
            message="Tạo món ăn thành công",
            error=None,
            data=db_item,
            path=request.url.path
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã món ăn (dish_code) đã tồn tại trong hệ thống."
        )
    except Exception as e:
        db.rollback()
        raise e

def get_menu_items(db: Session, request: Request):
    menu_items = db.query(MenuItem).all()
    return create_response(
        statusCode=status.HTTP_200_OK,
        message="Lấy danh sách món ăn thành công",
        error=None,
        data=menu_items,
        path=request.url.path
    )

def get_menu_item_by_id(db: Session, id: int, request: Request):
    menu_item = db.query(MenuItem).filter(MenuItem.id == id).first()
    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )
    return create_response(
        statusCode=status.HTTP_200_OK,
        message="Lấy chi tiết món ăn thành công",
        error=None,
        data=menu_item,
        path=request.url.path
    )

def update_menu_item_by_id(db: Session, id: int, update_menu_item: UpdateDish, request: Request):
    menu_item = db.query(MenuItem).filter(MenuItem.id == id).first()
    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )
    
    try:
        for key, value in update_menu_item.model_dump(exclude_unset=True).items():
            setattr(menu_item, key, value)
        
        db.commit()
        db.refresh(menu_item)
        return create_response(
            statusCode=status.HTTP_200_OK,
            message="Cập nhật món ăn thành công",
            error=None,
            data=menu_item,
            path=request.url.path
        )
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã món ăn (dish_code) bị trùng lặp khi cập nhật."
        )
    except Exception as e:
        db.rollback()
        raise e

def delete_menu_item_by_id(db: Session, id: int, request: Request):
    menu_item = db.query(MenuItem).filter(MenuItem.id == id).first()
    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )
    
    try:
        db.delete(menu_item)
        db.commit()
        return create_response(
            statusCode=status.HTTP_200_OK,
            message="Xóa món ăn thành công",
            error=None,
            data=None, 
            path=request.url.path
        )
    except Exception as e:
        db.rollback()
        raise e