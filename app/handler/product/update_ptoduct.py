from app.db.session import get_db
from app.service.product.update_product_service import update_prodcut_serv
from app.schemas.product import ProductOut, ProductUpdate
from app.schemas.exceptons import NotFoundError
from fastapi import Depends, APIRouter, HTTPException, status
import logging 
from sqlalchemy.orm import Session



logger = logging.getLogger(__name__)
router = APIRouter(tags=["Product"])

@router.put("/upadate/{product_id}", response_model=ProductOut)
def  update_prodcut(product_id: int, data: ProductUpdate, db:Session = Depends(get_db)):
    logger.info("Prodcut updated attempt", extra={"product_id": product_id})
    try:
        product = update_prodcut_serv(db, product_id, data)
    except NotFoundError as e:
        logger.warning("update_product failde", extra={
            "product_id":product_id, "reason":str(e)
            
        })
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    logger.info("Prodcut updated succeesed", extra={"product_id": product_id})
    
    return product
    