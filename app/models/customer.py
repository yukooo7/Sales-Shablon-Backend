from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, func, String
from app.db.base import Base
from datetime import datetime
from typing import List

class Customer(Base):
    __tablename__ = "customers"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), nullable= False)
    email: Mapped[str] = mapped_column(String(100), nullable=False, unique= True)
    password: Mapped[str] =mapped_column(String(255),nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True) ,server_default=func.now(), nullable=False)
    orders: Mapped[List["Order"]] = relationship(back_populates="customer", cascade="all, delete-orphan")
