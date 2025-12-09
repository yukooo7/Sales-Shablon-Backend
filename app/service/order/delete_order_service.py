from sqlalchemy.orm  import Session
from app.repository.order.delete_order import delete_order_repo
from app.repository.order.get_order_by_id import get_order_by_id_repo
from app.schemas.exceptons import NotFoundError


def delete_order_serv(db: Session, order_id: int):
    order = delete_order_repo(db, order_id)
    if order is None:
        raise NotFoundError("Order not Found")
    return {"msg": f"order {order_id} deleted sucessfully"}