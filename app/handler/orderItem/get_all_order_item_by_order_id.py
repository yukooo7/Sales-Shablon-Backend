from app.db.session import get_db
from app.service.order_item.get_all_order_by_order_id_service import get_order_item_by_order_id_serv
from app.schemas.exceptons import NotFoundError
from app.schemas.orderitem import OrderItemRead
from fastapi import HTTPException, Depends, status, APIRouter
from sqlalchemy.orm import Session
import logging
from typing import List



logger = logging.getLogger(__name__)
router = APIRouter(tags=["OrderItem"])

@router.get("/get_by_orders_id/{order_id}", response_model=List[OrderItemRead])
def get_orders_item_by_order_id(order_id: int, db: Session = Depends(get_db)):
    logger.info("get orderItem attempt", extra={"order_item_id": order_id})

    try:
        result = get_order_item_by_order_id_serv(db, order_id)
    except Exception as e:
        logger.error("get_order_item failed",
                     extra={"order_item_id": order_id, "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

    logger.info("get orderItem succeeded", extra={"order_item_id": order_id})
    return result
