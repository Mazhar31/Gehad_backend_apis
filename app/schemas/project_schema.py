"""Project Pydantic schemas."""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


class ProjectBase(BaseModel):
    name: str
    description: Optional[str] = None
    type: Optional[str] = None
    status: Optional[str] = "active"


class ProjectCreate(ProjectBase):
    company_id: int


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    type: Optional[str] = None
    status: Optional[str] = None


class Project(ProjectBase):
    id: int
    company_id: int
    created_at: datetime
    
    model_config = {"from_attributes": True}


class ProjectWithDashboards(Project):
    dashboards: List["Dashboard"] = []
    
    model_config = {"from_attributes": True}


# Forward reference resolution
from .dashboard_schema import Dashboard
ProjectWithDashboards.model_rebuild()