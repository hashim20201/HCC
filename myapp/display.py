from sqlalchemy.orm import Session
from .models import Product,Category
from .schemas import ProductCreate
from sqlalchemy import text

def get_products(db: Session):
    return db.query(Product).all()
# def get_student(db:Session ,student_id: int):
   # return db.query(Student).filter(Student.id==student_id).first()
   
#    query=text("select * from student where id=:student_id")
#    result=db.execute(query, {"student_id": student_id}).fetchone()
#    return result




def get_product(db: Session, product_id):
    query = text("SELECT * FROM products WHERE id = :product_id")
    result = db.execute(query, {"product_id": product_id}).fetchone()
    if result:
        return  dict(result._mapping)
    return None



   


def Product_remove(db:Session ,product_id):
        query = text("DELETE FROM products WHERE id = :product_id")
        result=db.execute(query, {"product_id": product_id})
        db.commit()
        return result.rowcount>0
    
    
    
    

def Product_update(db: Session, product_id: int, updated_data: dict):
    if not updated_data:
        return False  # No fields to update

    # Build dynamic SET clause
    set_clause = ", ".join([f"{key} = :{key}" for key in updated_data.keys()])
    query = text(f"UPDATE products SET {set_clause} WHERE id = :product_id")

    updated_data["product_id"] = product_id
    result = db.execute(query, updated_data)
    db.commit()
    return result.rowcount > 0  # True if a row was updated

  


def create_product(db: Session, product_data :dict):
    #student_model = StudentCreate(**student_data)
    new_product = Product(**product_data)
    #new_student = Student(**student_model.model_dump())
    #new_student = Student(**student.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product




# creating Categories


def list_category(db: Session):
    return db.query(Category).all()


def create_category(db: Session, category_data :dict):
    #student_model = StudentCreate(**student_data)
    new_category = Category(**category_data)
    #new_student = Student(**student_model.model_dump())
    #new_student = Student(**student.model_dump())
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    return new_category






