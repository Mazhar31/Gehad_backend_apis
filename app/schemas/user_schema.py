"""User Pydantic schemas."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    email: EmailStr
    name: str


class UserCreate(UserBase):
    role_id: int
    company_id: Optional[int] = None


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    name: Optional[str] = None
    role_id: Optional[int] = None
    company_id: Optional[int] = None


class User(UserBase):
    id: int
    role_id: int
    company_id: Optional[int] = None
    created_at: datetime
    
    model_config = {"from_attributes": True}


class UserWithRole(User):
    role_name: Optional[str] = None
    company_name: Optional[str] = None
    
    model_config = {"from_attributes": True}