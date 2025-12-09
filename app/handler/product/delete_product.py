from app.service.product.delete_product_service import delete_product_serv
from app.db.session import get_db
from fastapi import HTTPException, Depends, status, APIRouter
from sqlalchemy.orm  import Session
import logging
from app.schemas.exceptons import NotFoundError

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Product"])


@router.delete("/delete/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db))->dict:
    logger.info("Deleted attempt", extra={"product_id": product_id})
    try:
        product = delete_product_serv(db, product_id)
    except NotFoundError as e:
        logger.warning("Deleted_product failde",
                       extra={"product_id":product_id,
                              "reason": str(e)})
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        
        )
    logger.info("deleted_product succesed")
    return product