
from app.models.customer import Customer
from sqlalchemy import select
from sqlalchemy.orm import Session



def get_user_by_email(db:Session, email:str):
    stmt = select(Customer).where(Customer.email == email)
    result = db.execute(stmt).scalar_one_or_none()
    return result
