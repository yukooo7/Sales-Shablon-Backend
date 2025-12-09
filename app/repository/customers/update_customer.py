from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.customer import Customer
from typing import Dict, Any

def update_csutomer_repo(db: Session, user_id: int, data: Dict[str, Any]):
    stmt = select(Customer).where(Customer.id == user_id)
    result  = db.execute(stmt).scalar_one_or_none()
    if not result:
        return None
    for k, v in data.items():
        if hasattr(result, k):
            setattr(result, k, v)
    try:
        db.commit()
        db.refresh(result)
        return result       
    except Exception as e:
        db.rollback()
        raise e