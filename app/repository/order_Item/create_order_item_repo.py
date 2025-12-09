from sqlalchemy.orm import Session
from app.models.orderitem import OrderItem

def create_order_item_r(db:Session, data: OrderItem) -> OrderItem:
    try:
        db.add(data)
        db.commit()
        db.refresh(data)
        return data 
    except Exception as e:
        db.rollback()
        raise e