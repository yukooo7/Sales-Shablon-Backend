from pydantic import BaseModel, Field
from datetime import datetime
from app.enum import OrderStatus
from app.schemas.customer import CustomerOut


class OrderCreate(BaseModel):
    customer_id: int = Field(...)
    order_status: OrderStatus

class OrderOut(BaseModel):
    id: int
    customer_id: int
    order_status: OrderStatus
    created_at: datetime
    customer: CustomerOut

