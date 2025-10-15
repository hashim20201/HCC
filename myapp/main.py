#Texas2025

from fastapi import FastAPI, Depends,Request,HTTPException,Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse,JSONResponse

from sqlalchemy.orm import Session
from .database import SessionLocal
from . import display, schemas
from fastapi.templating import Jinja2Templates
from datetime import datetime



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # 👈 Your frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
templates = Jinja2Templates(directory="templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
        
# @app.get("/")
# def home(request: Request):
#     return templates.TemplateResponse("home.html", {"request": request})

@app.get("/products/")
def list_products(request:Request,db: Session = Depends(get_db)):
    products= display.get_products(db)
    #for st in products:
       #print(st.name)
    #return templates.TemplateResponse("product.html", {"request": request, "products": products})
    
    if products:
       
       return products
    else:
          return JSONResponse(content={"message": "No product found"}, status_code=404)

@app.get("/products/{product_id}")
def get_product(request:Request,product_id: int, db: Session = Depends(get_db)):

   product=display.get_product(db,product_id)
   return product
   #print(product.image_url)
   #return templates.TemplateResponse("sproduct.html", {"request": request, "product": product})


# @app.get("/product/add")
# def show_form(request: Request,db: Session = Depends(get_db)):
#     categories=display.list_category(db)
  
#     return templates.TemplateResponse("add_product.html", {"request": request,"categories": categories})





@app.post("/product/add")
def submit_form(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    product_data = product.dict()
    display.create_product(db, product_data)
    return {"message": "Product added successfully"}

    #return RedirectResponse(url="/products/", status_code=303)


 
@app.post("/product/remove")

def remove_product(request:Request,product_id: int=Form(...), db: Session = Depends(get_db)):
   result=display.Product_remove(db,product_id)
   if result:
     return JSONResponse(content={"message": "Product removed successfully"}, status_code=200)
   else:
       
        return JSONResponse(content={"message": "Product not found"}, status_code=404)
    
    

 

@app.put("/product/update/{product_id}")
async def update_product(request: Request, product_id: int , db: Session = Depends(get_db)):
    #print(request.json)
    updated_data = await request.json()  # expects JSON body with fields to update
    result = display.Product_update(db, product_id, updated_data)
    if result:
        return JSONResponse(content={"message": "Product updated successfully"}, status_code=200)
    else:
        return JSONResponse(content={"message": "Product not found or no changes made"}, status_code=404)
       
 

    
    
    
    
    
# Categories end points





@app.get("/categories")
def list_category(request:Request,db: Session = Depends(get_db)):
    category= display.list_category(db)
    return category
    # for st in category:
    #    print(st.name)
    # return templates.TemplateResponse("category.html", {"request": request, "categories": category})




# @app.get("/category/add")
# def show_form(request: Request):
  
#     return templates.TemplateResponse("add_category.html", {"request": request})

@app.post("/category/add")
def submit_form(request: Request,name: str = Form(...),db: Session = Depends(get_db)):
    
    

    category_data = {
        "name": name,
       
    }
    display.create_category(db, category_data)
    #return RedirectResponse(url="/categories/", status_code=303)

    






    
