from app.db.session import get_db
import logging
from app.schemas.customer import CustomerUpdate, CustomerOut
from fastapi import HTTPException, Depends, APIRouter, status
from app.service.customer.update_user_service import update_user_service
from app.schemas.exceptons import NotFoundError
from sqlalchemy.orm import  Session


logger = logging.getLogger(__name__)
router = APIRouter(tags=["User"])

@router.put("/update/{user_id}", response_model=CustomerOut)
def update_user(user_id: int,data: CustomerUpdate ,db: Session = Depends(get_db)):
    logger.info("update attempt",
                extra={'user_id': user_id})
    try:
        user = update_user_service(db, user_id, data)
    except NotFoundError as e:
        logger.warning("updated failed", 
                       extra={"user_id": user_id, "reason": str(e)})
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

    logger.info("updated succesed",
                extra={'user_id': user_id})
    return user