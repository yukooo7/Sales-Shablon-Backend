from sqlalchemy.orm  import Session
from app.repository.order.get_all_orders import get_all_order_repo


def get_all_orders_ser(db: Session):
    order = get_all_order_repo(db)
    return order


 