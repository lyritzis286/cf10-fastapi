import os
from decimal import Decimal

from dotenv import load_dotenv
from sqlalchemy import String, ForeignKey, create_engine, select, Numeric
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped, relationship, Session, selectinload

load_dotenv()



DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

class Base(DeclarativeBase):
    pass

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), index=True)

    category: Mapped["Category"] = relationship( back_populates="products")

class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

    products: Mapped[list["Product"]] = relationship(back_populates="category")

Base.metadata.create_all(engine)

with Session(engine) as session, session.begin():
    if session.scalar(select(Category).limit(1)) is None:
        session.add_all([
            Category(name="Laptops", products=[
                Product(name="Lenovo", price=Decimal("1200")),
                Product(name="Dell", price=Decimal("1000")),
            ]),
            Category(name="Ram", products=[
                Product(name="ddr4", price=Decimal("120")),
                Product(name="ddr5", price=Decimal("100")),
            ]),
            Category(name="Monitor", products=[
                Product(name="Hp 27", price=Decimal("200")),
                Product(name="Dell 27", price=Decimal("160")),
            ]),
        ])

with Session(engine) as session:
    categories = select(Category).options(selectinload(Category.products)).order_by(Category.id)
    for category in session.scalars(categories):
        print(f"{category.name}: {[p.name for p in category.products]}")

    laptop = session.scalar(select(Product).where(Product.name == "Lenovo"))
    print(f"Category: {laptop.category.name}")