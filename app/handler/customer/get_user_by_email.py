from fastapi import HTTPException, status, Depends, APIRouter
from sqlalchemy.orm  import Session
from app.schemas.exceptons import NotFoundError
from app.service.customer.get_user_by_email import get_user_by_email_ser
from app.schemas.customer import CustomerOut
from app.db.session import get_db
import logging

logger = logging.getLogger(__name__)
router = APIRouter(tags=["User"])

@router.get("/get_user_by_email", response_model=CustomerOut)
def get_user_by_email(email: str, db: Session= Depends(get_db)):
    logger.info("get_user_by_email attemp",
                extra={"user_email": email})
    try:
        user = get_user_by_email_ser(db, email)
    except NotFoundError as e:
        logger.warning("get_user field",
                       extra={"email": email, "reason": str(e)})
        raise HTTPException(staФСtus_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    
    logger.info("get_user succesed", extra={
        "email": email
    })
    return CustomerOut.model_validate(user)