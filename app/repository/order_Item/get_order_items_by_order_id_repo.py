from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.orderitem import OrderItem



def get_order_item_by_order_id_r(db:Session, order_id: int):
    stmt = select(OrderItem).where(OrderItem.order_id == order_id)
    result = db.execute(stmt).scalars().all()
    if not result:
        return []
    return result