from app.db.session import get_db
from app.service.order.create_order_service import create_order_serv
from app.schemas.exceptons import NotFoundError
from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
import logging
from app.schemas.order import OrderCreate, OrderOut


logger = logging.getLogger(__name__)
router = APIRouter(tags=['Order'])

@router.post("/create_order", response_model= OrderOut)
def create_order(data: OrderCreate, db: Session = Depends(get_db)):
    logger.info("Created ateempt",
                extra={"order":data})
    try:
        order = create_order_serv(db, data)
    except NotFoundError as e:
        logger.warning("created faild",
                       extra={"order": data, "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail= str(e)) 
    
    except Exception as e:
        logger.warning("created faild",
                       extra={"order": data, "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail= str(e)) 
    
    return order