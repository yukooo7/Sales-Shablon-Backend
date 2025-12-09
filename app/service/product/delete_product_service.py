from sqlalchemy.orm import Session
from app.repository.product.delete_product import delete_product_repo
from app.schemas.exceptons import NotFoundError

def delete_product_serv(db:Session, product_id: int):
        product =  delete_product_repo(db, product_id) 
        if product is None:
                raise(NotFoundError("Product not found"))
        return {"msg": f"product {product_id} deleted sucessfully"}
        