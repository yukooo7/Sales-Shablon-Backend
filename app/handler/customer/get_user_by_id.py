from fastapi import HTTPException, Depends, status, APIRouter
import logging
from app.db.session import get_db
from app.schemas.customer import CustomerOut
from app.service.customer.get_user_by_id import get_user_by_id_service
from sqlalchemy.orm import Session
from app.schemas.exceptons import NotFoundError

logger = logging.getLogger(__name__)
router = APIRouter(tags=["User"])

@router.get("/get_user/{user_id}", response_model=CustomerOut)
def get_user_by_id(user_id: int,  db: Session = Depends(get_db)):
    logger.info("get_user attemt", extra={"user_id": user_id})
    try:
        user = get_user_by_id_service(db, user_id)
    except NotFoundError as e:
        logger.warning("get_user field", extra={"user-id": user_id, 'reason': str(e)})
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    logger.info("get-user succesed",
                extra={"user_id": user_id})
    return user