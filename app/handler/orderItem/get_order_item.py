from app.db.session import get_db
from app.service.order_item.get_order_items_by_id import get_order_item_by_id_serv
from app.schemas.orderitem import OrderItemRead
from app.schemas.exceptons import NotFoundError
from fastapi import Depends, HTTPException, status, APIRouter
from sqlalchemy.orm  import Session
import logging


logger = logging.getLogger(__name__)
router = APIRouter(tags=["OrderItem"])

@router.get("/get_by_id/{order_item_id}", response_model=OrderItemRead)
def get_order_item_by_id(order_item_id: int, db: Session = Depends(get_db)):
    logger.info("get orderItem attempt", extra={"order_item_id": order_item_id})

    try:
        result = get_order_item_by_id_serv(db, order_item_id)
    except NotFoundError as e:
        logger.warning("get_order_item_id failed",
                       extra={"order_item_id": order_item_id, "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        logger.error("get_order_item failed",
                     extra={"order_item_id": order_item_id, "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

    logger.info("get orderItem succeeded", extra={"order_item_id": order_item_id})
    return result
