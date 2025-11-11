"""Role Pydantic schemas."""

from datetime import datetime
from typing import Optional, Dict, Any, List
from pydantic import BaseModel


class RoleBase(BaseModel):
    name: str
    permissions: Optional[Dict[str, Any]] = None


class RoleCreate(RoleBase):
    pass


class RoleUpdate(BaseModel):
    name: Optional[str] = None
    permissions: Optional[Dict[str, Any]] = None


class Role(RoleBase):
    id: int
    created_at: datetime
    
    model_config = {"from_attributes": True}