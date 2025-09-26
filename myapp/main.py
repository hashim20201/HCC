#Texas2025

from fastapi import FastAPI, Depends,Request,HTTPException,Form
from fastapi.responses import RedirectResponse

from sqlalchemy.orm import Session
from .database import SessionLocal
from . import display, schemas
from fastapi.templating import Jinja2Templates
from datetime import datetime

app = FastAPI()
templates = Jinja2Templates(directory="templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
        
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})

@app.get("/products/")
def list_products(request:Request,db: Session = Depends(get_db)):
    products= display.get_products(db)
    #for st in products:
       #print(st.name)
    return templates.TemplateResponse("product.html", {"request": request, "products": products})

@app.get("/products/{product_id}")
def get_product(request:Request,product_id: int, db: Session = Depends(get_db)):

   product=display.get_product(db,product_id)
   #print(product.image_url)
   return templates.TemplateResponse("sproduct.html", {"request": request, "product": product})


@app.get("/product/add")
def show_form(request: Request,db: Session = Depends(get_db)):
    categories=display.list_category(db)
  
    return templates.TemplateResponse("add_product.html", {"request": request,"categories": categories})



@app.post("/product/add")
def submit_form(request: Request,name: str = Form(...),price: int = Form(...), stock_quantity: int = Form(...),image_url:str=Form(...), category_id:int=Form(...),db: Session = Depends(get_db)):
    
    
 
    product_data = {
        "name": name,
        "price": price,
        "stock_quantity": stock_quantity,
        "image_url":image_url,
        "category_id": category_id 
    }
    display.create_product(db, product_data)
    return RedirectResponse(url="/products/", status_code=303)

@app.get("/product/remove")
def remove_product(request:Request):
     return templates.TemplateResponse("remove.html", {"request": request})
 
@app.post("/product/remove")
def remove_product(request:Request,product_id: int=Form(...), db: Session = Depends(get_db)):
   display.product_remove(db,product_id)
   return templates.TemplateResponse("remove.html", {
    "request": request,
    "message": "product deleted successfully"
})

    
    
    
    
    
# Categories end points





@app.get("/categories/")
def list_category(request:Request,db: Session = Depends(get_db)):
    category= display.list_category(db)
    for st in category:
       print(st.name)
    return templates.TemplateResponse("category.html", {"request": request, "categories": category})




@app.get("/category/add")
def show_form(request: Request):
  
    return templates.TemplateResponse("add_category.html", {"request": request})

@app.post("/category/add")
def submit_form(request: Request,name: str = Form(...),db: Session = Depends(get_db)):
    
    

    category_data = {
        "name": name,
       
    }
    display.create_category(db, category_data)
    return RedirectResponse(url="/categories/", status_code=303)

    






    
