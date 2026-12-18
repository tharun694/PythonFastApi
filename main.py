
from fastapi import FastAPI
from models import Product
app=FastAPI()

@app.get("/message")
def greet():
    return "welcome to project"

products=[
     Product(id=1,name='tharun',age=23,mark=90),
    Product(id=2,name='arun',age=23,mark=80),
    Product(id=3,name='varun',age=23,mark=80),
    Product(id=5,name='karma',age=23,mark=80)
]
@app.get("/products")
def allproducts():
    return products

@app.get("/product/{id}")
def get_product(id:int):
    for product in products:
        if product.id == id:
            return product
    return "Product not found"


@app.put("/product/{id}/{name}")
def update_product(id:int,name:str):
    for product in products:
        if product.id==id:
            product.name=name
    return  "product  details updated sucessfully"   

@app.delete("/item/{id}")
def delete_product(id: int):
    for product in products:
            if product.id==id:
                products.remove(product)
                break                
    return  "product  details deleted sucessfully" 

@app.post("/product")
def add_product(product:Product):
    products.append(product)
    return "sucesfully add the product"
      

  
