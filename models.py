from pydantic import BaseModel

class Product(BaseModel):
    id:int
    name:str
    age:int
    mark:int

    # def __init__(self,id,name,age,mark):
    #   self.id=id
    #   self.name=name
    #   self.age=age
    #   self.mark=mark