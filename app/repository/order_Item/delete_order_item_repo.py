from sqlalchemy.orm import Session
from sqlalchemy import select
from  app.models.orderitem import OrderItem

def delete_order_item_r(db: Session, order_item_id: int):
    stmt = select(OrderItem).where(OrderItem.id == order_item_id)
    result = db.execute(stmt).scalar_one_or_none()

    if result is None:
        return None

    try:
        db.delete(result)
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise e
