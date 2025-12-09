from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.orderitem import OrderItem



def get_orderitem_by_id_r(db: Session, order_item_id: int):
    stmt = select(OrderItem).where(OrderItem.id == order_item_id)
    result = db.execute(stmt).scalar_one_or_none()
    if result is None:
        return None
    return result
