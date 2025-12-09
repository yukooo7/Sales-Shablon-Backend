from sqlalchemy.orm import Session
from app.repository.product.get_all_product import get_all_product_repo


def get_all_product_serv(db :Session):
    product = get_all_product_repo(db)
    return product