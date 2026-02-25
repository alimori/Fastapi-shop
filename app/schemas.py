# from pydantic import BaseModel
# from typing import List

# class UserCreate(BaseModel):
#     name: str


# class ProductCreate(BaseModel):
#     name: str
#     price: float


# class OrderItemCreate(BaseModel):
#     product_id: int
#     quantity: int = 1


# class OrderCreate(BaseModel):
#     user_id: int
#     items: List[OrderItemCreate]
from pydantic import BaseModel
from typing import List

# User
class UserCreate(BaseModel):
    name: str

# Response model
class User(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True  # important for SQLAlchemy models
   

# Product
class ProductCreate(BaseModel):
    name: str
    price: float

# Order item
class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int = 1

# Order
class OrderCreate(BaseModel):
    user_id: int
    items: List[OrderItemCreate]
