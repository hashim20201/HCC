from pydantic import BaseModel, EmailStr
from datetime import datetime

class ProductOut(BaseModel):
    id: int
    price: int
    stock_quantity: int
    image_url: str
    
class ProductCreate(BaseModel):
    name: str
    price: int
    stock_quantity: int
    image_url: str



class CategoryOut(BaseModel):
    id: int
    name: str

    class Config:
        orm_mode = True

    
    
    
    
    
    

