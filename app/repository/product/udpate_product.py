from sqlalchemy.orm  import Session
from sqlalchemy import select
from app.models.product import Product
from typing import Dict, Any

def update_product_repo(db:Session, product_id: int, data: Dict[str, Any]):
    stmt = select(Product).where(Product.id == product_id)
    result = db.execute(stmt).scalar_one_or_none()

    if result is None:
        return None
    for k, v in data.items():
        if hasattr(result, k):
            setattr(result, k, v)
    try:
        db.commit()
        db.refresh(result)
        return result
    except Exception as e:
        db.rollback()
        raise e