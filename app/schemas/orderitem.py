from pydantic import BaseModel, Field


class OrderItemCreate(BaseModel):
    order_id: int = Field(...)
    product_id: int = Field(...)
    qnt: int = Field(..., gt=0)


class OrderItemRead(BaseModel):
    id: int
    product_id: int
    qnt: int
    order_id: int
    
    model_config = {
        "from_attributes": True
    }

from typing import Optional

class OrderItemUpdate(BaseModel):
    qnt: Optional[int] = Field(None, gt=0)
