from app.db.session import get_db
from app.service.order.delete_order_service import delete_order_serv
from app.schemas.exceptons import NotFoundError
from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
import logging


logger = logging.getLogger(__name__)
router = APIRouter(tags=['Order'])

@router.delete("/delete_order/{order_id}")
def delete_order(order_id: int, db: Session = Depends(get_db)):
    logger.info("deleted attempt", extra={"order_id":order_id})
    try:
        deleted_order = delete_order_serv(db, order_id)
    except NotFoundError as e:
        logger.warning("deleted faild",
                       extra={"order_id": order_id, "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    logger.info("deleted succesed",
                extra={"order_id": order_id})
    return deleted_order