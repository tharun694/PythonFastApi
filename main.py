
from fastapi import FastAPI
from models import Product
from databaseConfig import session,engine 
import Product as ProductTable
from sqlalchemy.orm import Session,Depends
import models
app=FastAPI()

ProductTable.Base.metadata.create_all(bind=engine)

@app.get("/message")
def greet():
    return "welcome to project"

products=[
    
    Product(id=3,name='varun',age=23,mark=80),
    Product(id=5,name='karma',age=23,mark=80)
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
def allproducts(db:session ):
    db=session
    
    return products

@app.get("/product/{id}")
def get_product(id:int):
    for product in products:
        if product.id == id:
            return product

@app.put("/product/{id}")
def update_product(id:int,item:Product):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]=item
            return  "product  details updated sucessfully"

    return  "product not found"

@app.delete("/item/{id}")
def delete_product(id: int):
    for product in products:
            if product.id==id:
                products.remove(product)
                return "product  details deleted sucessfully"
    return "Product not found"


@app.post("/product")
def add_product(product:Product):
    products.append(product)
    return "sucesfully add the product"
      

  
