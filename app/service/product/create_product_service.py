from sqlalchemy.orm import Session
from app.repository.product.cretate_product import create_product_repo
from app.schemas.product import ProductCreate
from app.models.product import Product

def create_product_serv(db: Session, data: ProductCreate):
    new_data = Product(**data.dict())
    created_prod = create_product_repo(db, new_data)
    return created_prod
