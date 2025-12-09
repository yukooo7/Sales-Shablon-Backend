from sqlalchemy.orm import Session
from app.repository.order_Item.update_order_item_repo import update_order_item_r
from app.schemas.exceptons import NotFoundError
from app.schemas.orderitem import OrderItemUpdate

def update_order_item_serv(db: Session,order_item_id: int, data: OrderItemUpdate):

    new_order = update_order_item_r(db, order_item_id, data.dict(exclude_unset=True))
    if new_order is None:
        raise NotFoundError("OrderItem not found")
    return new_order