from sqlalchemy.orm import Session
from app.models.orderitem import OrderItem
from sqlalchemy import delete


def delete_order_item_by_order_id_r(db: Session, order_id: int):
   
    stmt = delete(OrderItem).where(OrderItem.order_id == order_id)
        
    order_exist = db.execute(stmt)
    result = order_exist.rowcount
    if result < 1:
        return None
    try:
        db.commit()
 
    except Exception as e:
        db.rollback()
        raise e
    


