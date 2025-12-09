from sqlalchemy.orm import Session
from app.models.customer import Customer

def register_repo(db: Session, data: Customer):
    try:
        db.add(data)
        db.commit()
        db.refresh(data)
        return data
    except Exception as e:
        db.rollback()
        raise e
