from app.service.order_item.create_order_item_service import create_order_item_serv
from app.schemas.orderitem import OrderItemCreate, OrderItemRead
from app.db.session import get_db
from fastapi import HTTPException,status, APIRouter, Depends
from sqlalchemy.orm import Session
import logging
from app.schemas.exceptons import NotFoundError

logger = logging.getLogger(__name__)
router = APIRouter(tags=["OrderItem"])

@router.post("/create", response_model=OrderItemRead)
def create_orderitem(data: OrderItemCreate, db: Session = Depends(get_db)):
    logger.info("Cretate OrderItem attempt", extra={"order_item": data})
    try:
        order_i = create_order_item_serv(db, data)
    except NotFoundError as e:
        logger.warning("create_order_item failde",
                       extra={"order_item": data, 
                              "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    
    logger.info("create_order_item succeesed",
                extra={"order_item": data})
    return order_i
    