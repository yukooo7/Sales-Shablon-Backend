from sqlalchemy.orm import Session
from app.repository.order_Item.delete_order_items_by_order_id_repo import delete_order_item_by_order_id_r
from app.schemas.exceptons import NotFoundError

def delete_order_item_serv(db: Session, order_id: int):
    order_item = delete_order_item_by_order_id_r(db, order_id)
    if order_item is None:
        raise NotFoundError("orderITEM not found")

    return {'msg': f"order_item {order_id} deleted sucessfully"}
