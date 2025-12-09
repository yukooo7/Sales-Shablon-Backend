from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base import Base
from sqlalchemy import  ForeignKey, Integer



class OrderItem(Base):
    __tablename__ = "order_items"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    order_id : Mapped[int] = mapped_column(ForeignKey("orders.id", ondelete='CASCADE'), nullable=False)
    order: Mapped["Order"] = relationship(back_populates="order_items")
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id", ondelete="CASCADE"),nullable=False)
    product: Mapped["Product"] = relationship(back_populates="order_items")
    qnt: Mapped[int] = mapped_column(Integer, nullable=False)