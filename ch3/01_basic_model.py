
from pydantic import BaseModel

class Item(BaseModel):
    name:str
    description: str | None = None
    price: float
    tax: float|None = None

item  = Item(name = "Laptop",
             price= 600)

print(item.name)
print(item.price)