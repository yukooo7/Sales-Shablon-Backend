from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.product import Product


def get_product_by_id_repo(db:Session, product_id:int):
    stmt = select(Product).where(Product.id == product_id)
    result = db.execute(stmt).scalar_one_or_none()
    if result is None:
        return None
    return result