from pydantic import BaseModel, Field
from typing import Optional


class ProductCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: str = Field(..., min_length=1)
    price: float = Field(...)
    stock: int = Field(..., gt=1)



class ProductOut(BaseModel):
    id: int
    title: str
    description: str
    price: float
    stock: int
    model_config = {
        "from_attributes": True
    }
    


class ProductUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1)
    description: Optional[str] = Field(None, min_length=1)
    price: Optional[float] = Field(None, ge=0)
    stock: Optional[int] = Field(None, ge=1)
