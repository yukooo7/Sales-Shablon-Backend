import logging
from fastapi import HTTPException, status , Depends, APIRouter
from app.service.customer.delete_user_service import delete_customer_serv
from sqlalchemy.orm  import Session
from app.db.session import get_db
from app.schemas.exceptons import NotFoundError


logger = logging.getLogger(__name__)
router = APIRouter(tags=["User"])

@router.delete("/delete_user")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    logger.info("Deleted attempt", extra={"user_id": user_id})
    try:
        deleted_user = delete_customer_serv(db, user_id)
    except NotFoundError as e:
        logger.warning("deleted field",
                       extra={"user_id": user_id, "reason": str(e)})
        raise HTTPException(status_code=404, detail=str(e))
    logger.info("deleted succeded", extra= {"user_id": user_id})
    return deleted_user