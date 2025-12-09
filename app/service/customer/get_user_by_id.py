from sqlalchemy.orm import Session
from app.repository.customers.getUserByID import get_customer_by_repo
from app.schemas.exceptons import NotFoundError

def get_user_by_id_service(db:Session, user_id:int):
    customer = get_customer_by_repo(db, user_id)
    if not customer:
        raise NotFoundError("customer not found")
    
    return customer