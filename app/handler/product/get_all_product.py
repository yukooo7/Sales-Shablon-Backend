from app.db.session import get_db
from app.service.product.get_all_product_service import get_all_product_serv
from app.schemas.product import ProductOut
from typing import List
from fastapi import Depends, APIRouter
import logging 
from sqlalchemy.orm import Session


logger = logging.getLogger(__name__)
router = APIRouter(tags=["Product"])

@router.get("/get_all", response_model=List[ProductOut])
def get_all_product(db: Session = Depends(get_db)) -> List[ProductOut]:
    logger.info("Get_all_producs attept")
    products = get_all_product_serv(db)
    logger.info("get_all_products succesed")
    return products