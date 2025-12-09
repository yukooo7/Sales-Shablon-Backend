from sqlalchemy.orm import Session
from app.schemas.exceptons import NotFoundError
from app.repository.customers.getUserByEmail import get_user_by_email


def get_user_by_email_ser(db: Session, email:str):
    user = get_user_by_email(db, email)
    if not user:
       raise NotFoundError("USer not found")
    return user