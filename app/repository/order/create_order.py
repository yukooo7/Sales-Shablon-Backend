from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.order import Order


def create_order_repo(db:Session, data:Order):
    try:
        db.add(data)
        db.commit()
        db.refresh(data)
        return data
    except Exception as e:
        db.rollback()
        raise e
