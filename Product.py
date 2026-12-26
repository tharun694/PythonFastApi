from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column,Integer,String
Base=declarative_base()
class Product(Base):
    __tablename__ = "product"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    description=Column(String)
    price=Column(Integer)
    quantity=Column(Integer)
    # id:int
    #     name:str
    #     description:str
    #     price:int
    #     quantity:int