from app.service.product.create_product_service import create_product_serv
from app.db.session import get_db
from app.schemas.product import ProductOut, ProductCreate
from fastapi import HTTPException, Depends, status, APIRouter
from sqlalchemy.orm  import Session
import logging


logger = logging.getLogger(__name__)
router = APIRouter(tags=["Product"])

@router.post("/create", response_model=ProductOut)
def create_product(data: ProductCreate, db: Session = Depends(get_db)):
    logger.info("Create attempt",
                extra={"product": data})
    try:
        product = create_product_serv(db, data)
    except Exception as e:
        logger.warning(
            "created_product failde",
            extra={"product": data, "reason": str(e)}
        )
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    logger.info("created_product succesed")
    
    return product