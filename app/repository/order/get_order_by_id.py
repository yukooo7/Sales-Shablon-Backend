from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.order import Order


def get_order_by_id_repo(db:Session, order_id: int):
    stmt = select(Order).where(Order.id == order_id)
    result = db.execute(stmt).scalar_one_or_none()
    if not result:
        return None
    return result