from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import Optional

class CustomerRegister(BaseModel):
    username: str = Field(..., min_length=1)
    email:EmailStr = Field(...)
    password: str = Field(..., min_length=8, max_length=64)

class CustomerLogin(BaseModel):
    email:EmailStr = Field(...)
    password: str = Field(..., min_length=8, max_length=64)


class CustomerOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    created_at: datetime


class CustomerUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=1)
    email: Optional[str] = Field(None, min_length=1)
