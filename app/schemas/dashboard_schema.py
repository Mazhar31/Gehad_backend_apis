"""Dashboard Pydantic schemas."""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


class DashboardBase(BaseModel):
    title: str
    description: Optional[str] = None


class DashboardCreate(DashboardBase):
    project_id: int


class DashboardUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None


class Dashboard(DashboardBase):
    id: int
    project_id: int
    created_at: datetime
    
    model_config = {"from_attributes": True}


class DashboardWithSessions(Dashboard):
    sessions: List["Session"] = []
    
    model_config = {"from_attributes": True}


# Forward reference resolution
from .session_schema import Session
DashboardWithSessions.model_rebuild()