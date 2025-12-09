from sqlalchemy.orm import Session
from app.repository.product.udpate_product import update_product_repo
from app.schemas.product import ProductUpdate
from app.schemas.exceptons import NotFoundError



def update_prodcut_serv(db: Session, product_id: int, data: ProductUpdate):
    product_data = data.model_dump(exclude_unset=True)
    updated_product = update_product_repo(db, product_id, product_data)
    if updated_product is None:
        raise NotFoundError("prodcut_not found")
    return updated_product