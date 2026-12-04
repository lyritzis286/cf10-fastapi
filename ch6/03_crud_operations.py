import os
from datetime import datetime

from dotenv import load_dotenv
from decimal import Decimal


from sqlalchemy import create_engine, String, Numeric, func, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session


load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, echo=True)

class Base(DeclarativeBase):
    pass

class Item(Base):
    __tablename__ = "Item"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), index=True)

    description: Mapped[str] = mapped_column(String(500))

    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    created_at: Mapped[datetime] = mapped_column(
        server_default=func.now()
    )

Base.metadata.create_all(engine)

#Create
with Session(engine) as session, session.begin():
    item = Item(name= "Ram", description="64GB DDR5", price=Decimal("270.99"))
    session.add(item)
    session.flush()
    created_id = item.id

input("Press Enter to continue to read, update, and delete operations...")

#Read
with Session(engine) as session:
    items = session.scalars(select(Item).order_by(Item.id)).all()

for  i in items:
    print(f"ID: {i.id}, Name: {i.name}, Description: {i.description}, Price: {i.price}, Created At: {i.created_at}")

input("Press Enter to continue to update and delete operations...")
#Update
with Session(engine) as session, session.begin():
    item = session.get(Item, created_id)
    if item:
        item.price = Decimal("299.99")
        print(f"Updated Price: {item.price}")
    else:
        print(f"Item {created_id} not found for update.")
input("Press Enter to continue to delete operation...")
#delete
with Session(engine) as session, session.begin():
    item = session.get(Item, created_id)
    if item:
        session.delete(item)
        print(f"Deleted Item with ID: {created_id}")
    else:
        print(f"Item {created_id} not found for deletion.")
input("Press Enter to exit...")