from sqlalchemy.orm import Session
from app.repository.customers.update_customer import update_csutomer_repo
from app.repository.customers.getUserByID import get_customer_by_repo
from app.schemas.exceptons import NotFoundError
from app.schemas.customer import CustomerUpdate

def update_user_service(db: Session, user_id:int, data:CustomerUpdate):
    updated = update_csutomer_repo(db, user_id, data.dict(exclude_unset=True))
    if updated is None:
        raise NotFoundError("User not found")
    return updated