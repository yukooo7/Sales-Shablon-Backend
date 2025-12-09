from sqlalchemy.orm import Session
from app.repository.customers.delete_custome import delete_customer
from app.repository.customers.getUserByID import get_customer_by_repo
from app.schemas.exceptons import NotFoundError

def delete_customer_serv(db: Session, user_id: int):
    user = get_customer_by_repo(db, user_id)
    if not user:
        raise NotFoundError("User not found")
    
    delete_customer(db, user_id)
    return {"sms": "User delete sucessfuly"}