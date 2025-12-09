from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.order import Order


def delete_order_repo(db:Session, order_id: int):
    stmt = select(Order).where(Order.id == order_id)
    result = db.execute(stmt).scalar_one_or_none()
    if result is None:
        return None
    try:
        db.delete(result)
        db.commit()
        return result

    except Exception as e:
        db.rollback()
        raise e
