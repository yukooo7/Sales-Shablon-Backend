from sqlalchemy import String, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from typing import List

class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    price: Mapped[float] = mapped_column(Numeric(10, 2),nullable=False)
    stock: Mapped[int] = mapped_column(nullable=False)
    order_item: Mapped[List["OrderItem"]] = relationship(back_populates="products", cascade="all, delete-orphan")

