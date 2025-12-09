from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.customer import Customer


def get_customer_by_repo(db: Session, user_id: int):
    stmt = select(Customer).where(Customer.id == user_id)
    result = db.execute(stmt).scalar_one_or_none()
    return result