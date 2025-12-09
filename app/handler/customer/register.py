import logging

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.customer import CustomerRegister, CustomerOut
from app.db.session import get_db
from app.service.customer.creat_user_service import register_service
from app.schemas.exceptons import ValidatorError, ConflictError


logger = logging.getLogger(__name__)
router = APIRouter(tags=["Auth"])

@router.post("/register", response_model=CustomerOut)
def regiter(data: CustomerRegister, db: Session = Depends(get_db)):
    logger.info("Register attempt", extra={"username": data.username})
    try:
        new_user = register_service(db, data)
    except ConflictError as e:
        logger.warning("login faeld",
                       extra={"email":data.email, "reason": str(e)})
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail=str(e)
        )
    
    except ValidatorError as e:
        logger.warning("LOgin faled",
                       extra={"email": data.email, "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    
    logger.info("Register succeeded", extra={"username": data.username})
    return CustomerOut.model_validate(new_user)
    