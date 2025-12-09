from sqlalchemy.orm import Session
from app.models.product import Product


def create_product_repo(db: Session, data: Product):
    try:
        db.add(data)
        db.commit()
        db.refresh(data)
        return data
    except Exception as e:
        db.rollback()
        raise e