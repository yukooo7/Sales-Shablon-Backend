from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.customer import Customer


def delete_customer(db: Session, user_id: int):
    stmt = select(Customer).where(Customer.id == user_id)
    result = db.execute(stmt).scalar_one_or_none()
    try:
        db.delete(result)
        db.commit()
    except Exception as e:
        raise e