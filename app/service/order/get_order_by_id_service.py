from sqlalchemy.orm import Session
from app.repository.order.get_order_by_id import get_order_by_id_repo
from app.schemas.exceptons import NotFoundError

def get_order_by_id_serv(db:Session, order_id: int):
    order = get_order_by_id_repo(db, order_id)
    if order is None:
        raise NotFoundError("Order not Found")
    return order