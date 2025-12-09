from sqlalchemy.orm import Session
from app.repository.order_Item.get_order_item_by_id_repo import get_orderitem_by_id_r
from app.schemas.exceptons import NotFoundError



def get_order_item_by_id_serv(db: Session, order_item_id: int):
    order_item = get_orderitem_by_id_r(db, order_item_id)
    if order_item is None:
        raise NotFoundError("OrderItem not found")
    return order_item