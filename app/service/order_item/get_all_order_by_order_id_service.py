from sqlalchemy.orm import Session
from app.repository.order_Item.get_order_items_by_order_id_repo import get_order_item_by_order_id_r


def get_order_item_by_order_id_serv(db: Session, order_id: int):
    
    order_item = get_order_item_by_order_id_r(db, order_id)
    return order_item
