from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.orderitem import OrderItem
from typing import Dict, Any

def update_order_item_r(db:Session, order_item_id: int, data:Dict[str, Any]):
    stmt = select(OrderItem).where(OrderItem.id == order_item_id)
    result = db.execute(stmt).scalar_one_or_none()
    if not result:
        return None
    for k, v in data.items():
        if hasattr(result, k):
            setattr(result, k, v)
    try:
        db.commit()
        db.refresh(result)
        return result       
    except Exception as e:
        db.rollback()
        raise e