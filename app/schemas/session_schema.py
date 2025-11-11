"""Session Pydantic schemas."""

from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel


class SessionBase(BaseModel):
    name: str
    data: Optional[Dict[str, Any]] = None


class SessionCreate(SessionBase):
    dashboard_id: int


class SessionUpdate(BaseModel):
    name: Optional[str] = None
    data: Optional[Dict[str, Any]] = None


class Session(SessionBase):
    id: int
    dashboard_id: int
    created_at: datetime
    
    model_config = {"from_attributes": True}