
from fastapi import FastAPI
from models import Product
app=FastAPI()

@app.get("/message")
def greet():
    return "welcome to project"

products=[
    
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
      

  
