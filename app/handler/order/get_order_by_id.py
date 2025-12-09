from app.db.session import get_db
from app.service.order.get_order_by_id_service import get_order_by_id_serv
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import logging
from app.schemas.order import OrderOut
from app.schemas.exceptons import NotFoundError


logger = logging.getLogger(__name__)
router = APIRouter(tags=['Order'])

@router.get("/orders/{order_id}", response_model=OrderOut)
def get_order_by_id(order_id: int, db: Session = Depends(get_db)):
    logger.info("get_orders attempt", extra={"order_id": order_id})
    try:
        orders = get_order_by_id_serv(db, order_id)
    except NotFoundError as e:
        logger.warning("get_order failed", extra={"order_id": order_id, 'reason': str(e)})
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    logger.info("LOgger succesed", extra={"order_id": order_id})
    return orders
    