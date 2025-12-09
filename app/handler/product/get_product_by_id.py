from app.db.session import get_db
from app.service.product.get_product_by_id_service import get_product_by_id_serv
from app.schemas.product import ProductOut
from app.schemas.exceptons import NotFoundError
from fastapi import Depends, APIRouter, HTTPException, status
import logging 
from sqlalchemy.orm import Session



logger = logging.getLogger(__name__)
router = APIRouter(tags=["Product"])

@router.get("/get_product/{product_id}", response_model=ProductOut)
def get_product_by_id(product_id:int, db: Session = Depends(get_db)) ->ProductOut:
    logger.info("Get_all_producs attempt")
    try:
        product = get_product_by_id_serv(db, product_id)
    except NotFoundError as e:
        logger.warning(
            "get_product failde",
            extra={"product_id": product_id,
                   "reason": str(e)}
        )
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=str(e))
    
    logger.info("get_product succeesed")
    return product