from app.service.order_item.update_order_item_service import update_order_item_serv
from app.schemas.orderitem import OrderItemUpdate, OrderItemRead
from app.db.session import get_db
from fastapi import HTTPException,status, APIRouter, Depends
from sqlalchemy.orm import Session
import logging
from app.schemas.exceptons import NotFoundError

logger = logging.getLogger(__name__)
router = APIRouter(tags=["OrderItem"])


@router.put("/update/{order_item_id}", response_model=OrderItemRead)
def update_order_item(order_item_id: int, data: OrderItemUpdate, db:Session = Depends(get_db)):
    logger.info("update_order_item attempt", extra={"order_item_id": order_item_id})
    try:
        order_i = update_order_item_serv(db, order_item_id, data)
    except NotFoundError as e:
        logger.warning("update_order_item failde",
                       extra={"order_item_id": order_item_id,
                              "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        logger.warning("update_order_item failde",
                       extra={"order_item_id": order_item_id,
                              "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    
    logger.info("Update order_item succeesed", extra={"order_item_id": order_item_id})
    return order_i