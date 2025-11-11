"""Company Pydantic schemas."""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


class CompanyBase(BaseModel):
    name: str
    description: Optional[str] = None


class CompanyCreate(CompanyBase):
    pass


class CompanyUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class Company(CompanyBase):
    id: int
    created_at: datetime
    
    model_config = {"from_attributes": True}


class CompanyWithProjects(Company):
    projects: List["Project"] = []
    
    model_config = {"from_attributes": True}


# Forward reference resolution
from .project_schema import Project
CompanyWithProjects.model_rebuild()