from sqlalchemy.orm import Session 
from sqlalchemy import select
from app.models.order import Order



def get_all_order_repo(db:Session):
    stmt = select(Order)
    result = db.execute(stmt).scalars().all()
    if not result:
        return []
    return result
