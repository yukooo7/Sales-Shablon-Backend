from sqlalchemy.orm import Session
from app.repository.order_Item.delete_order_item_repo import delete_order_item_r
from app.schemas.exceptons import NotFoundError



def delete_order_item_serv(db: Session, order_item_id: int):
    deleted = delete_order_item_r(db, order_item_id)

    if deleted is None:
        raise NotFoundError("OrderItem not found")

    return {"msg": f"OrderItem {order_item_id} deleted successfully"}
