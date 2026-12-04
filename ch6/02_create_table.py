import os
from datetime import datetime

from dotenv import load_dotenv
from decimal import Decimal
from sqlalchemy import create_engine, String, Numeric, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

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
print("Table created successfully!")