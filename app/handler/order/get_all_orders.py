from app.db.session import get_db
from app.service.order.get_all_order_service import get_all_orders_ser
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import logging
from app.schemas.order import OrderOut
from typing import List


logger = logging.getLogger(__name__)
router = APIRouter(tags=['Order'])

@router.get("/all_orders", response_model=List[OrderOut])
def get_all_order(db: Session = Depends(get_db)):
    logger.info("get_orders attempt")
    orders = get_all_orders_ser(db)
    logger.info("LOgger succesed")
    return orders
    