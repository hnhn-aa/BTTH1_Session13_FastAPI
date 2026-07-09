from pydantic import BaseModel, Field
from typing import Literal

class DishBase(BaseModel):
    dish_code: str = Field(min_length=1, max_length=50) 
    dish_name: str = Field(min_length=1, max_length=100)
    calorie_count: int = Field(gt=0)
    price: float = Field(gt=0)
    status: Literal["AVAILABLE", "OUT_OF_STOCK"] = Field(default="AVAILABLE")

class CreateDish(DishBase):
    pass

class UpdateDish(DishBase):
    pass

class DishResponse(DishBase):
    id: int

    class Config:
        from_attributes = True