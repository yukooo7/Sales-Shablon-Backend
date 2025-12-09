from sqlalchemy.orm import Session
from app.core.security import get_password_hash
from app.repository.customers.getUserByEmail import get_user_by_email
from app.schemas.customer import CustomerRegister
from app.repository.customers.register import register_repo
from app.models.customer import Customer
from app.schemas.exceptons import ConflictError, ValidatorError


def register_service(db: Session, data: CustomerRegister):
    user = get_user_by_email(db, data.email)
    if user:
        raise ConflictError("User alreade exist")
    
    if not (8 <= len(data.password) <= 64):
        raise ValidatorError("Не праельно ввдеен пароль")
    
    new_pass = get_password_hash(data.password)
 
    new_user = Customer(
        username= data.username,
        email=data.email,
        password=new_pass
        )
    saved_user = register_repo(db, new_user)

    return saved_user
    
    

    
