from sqlalchemy.orm import Session
from app.repository.product.get_product_by_id import get_product_by_id_repo
from app.schemas.exceptons import NotFoundError

def get_product_by_id_serv(db: Session, product_id: int):
    product = get_product_by_id_repo(db, product_id)
    if not product:
        raise NotFoundError
    return product
