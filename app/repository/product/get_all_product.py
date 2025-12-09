from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.product import Product


def get_all_product_repo(db:Session):
    stmt = select(Product)
    result = db.execute(stmt).scalars().all()
    if not result:
        return []
    return result