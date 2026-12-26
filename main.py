
from fastapi import FastAPI,Depends
from models import Product
from fastapi.middleware.cors import CORSMiddleware
from databaseConfig import session,engine 
import Product as ProductTable
from sqlalchemy.orm import Session
import models
app=FastAPI()
app.add_middleware(
   CORSMiddleware,
   allow_origins="http://localhost:3000",
   allow_methods=["*"]
)
ProductTable.Base.metadata.create_all(bind=engine)

@app.get("/message")
def greet():
    return "welcome to project"

products=[
    
    Product(id=3,name='varun',description='a student',price=100,quantity=10),
    Product(id=5,name='karma',description='another student',price=150,quantity=5)
]
def init_db():
    db=session()
    count=db.query(ProductTable.Product).count
    if count==0:
     for product in products:
        db.add(ProductTable.Product(**product.model_dump()))
     db.commit()

init_db() 
def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close() 

@app.get("/products")
def allproducts(db:Session=Depends(get_db)):
    db_products=db.query(ProductTable.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product(id:int,db:Session=Depends(get_db)):
    db_product=db.query(ProductTable.Product).filter(ProductTable.Product.id==id).first()
    return db_product

@app.put("/product/{id}")
def update_product(id:int,item:Product,db:Session=Depends(get_db)):
    db_product=db.query(ProductTable.Product).filter(ProductTable.Product.id==id).first()
    if db_product:
        db_product.name=item.name
        db_product.description=item.description
        db_product.price=item.price
        db_product.quantity=item.quantity
        db.commit()
        return  "product  details updated successfully"  
    else:
        return "Product not exist to update"


@app.delete("/item/{id}")
def delete_product(id: int,db:Session=Depends(get_db)):
   db_product=db.query(ProductTable.Product).filter(ProductTable.Product.id==id).first()
   if db_product:
    db.delete(db_product)
    db.commit()
    return "Product deleted successfully"
   return "product not found"
 


@app.post("/product")
def add_product(product:Product,db:Session=Depends(get_db)):
    db.add(ProductTable.Product(**product.model_dump()))
    db.commit()
    return "sucesfully add the product"
      

  
