from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


# Import models for Alembic's autogeneration discovery.
from app.models.customer import Customer  # noqa: E402,F401
from app.models.order import Order  # noqa: E402,F401
from app.models.product import Product  # noqa: E402,F401
from app.models.orderitem import OrderItem  # noqa: E402,F401


__all__ = ("Base", "Customer", "Order", "Product", "OrderItem")

