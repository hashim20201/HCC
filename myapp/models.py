from sqlalchemy import Column, Integer, String,TIMESTAMP,ForeignKey,Float
from sqlalchemy.orm import relationship

from myapp.database import Base

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    stock_quantity = Column(Integer, nullable=False)
    image_url= Column(String, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    category = relationship("Category", back_populates="products")
  
    
    def __str__(self):
        return f"<product_id={self.id} name={self.name} price={self.price}>"
    
class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    products = relationship("Product", back_populates="category")
    
    
    def __str__(self):
        return f"<product_id={self.id} name={self.name}>"
