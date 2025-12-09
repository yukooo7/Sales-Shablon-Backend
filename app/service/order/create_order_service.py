from sqlalchemy.orm import Session
from app.repository.order.create_order import create_order_repo
from app.repository.customers.getUserByID import get_customer_by_repo
from app.schemas.order import OrderCreate
from app.models.order import Order
from app.models.customer import Customer
from app.schemas.exceptons import NotFoundError

def create_order_serv(db: Session, data : OrderCreate):
    customer = get_customer_by_repo(db, data.customer_id)
    if not customer:
        raise NotFoundError("Customer Not Found")

    new_data = Order(**data.model_dump())

    created_order = create_order_repo(db, new_data)
    return created_order



