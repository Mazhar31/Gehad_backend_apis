"""Admin-specific Pydantic schemas."""

from typing import Optional
from pydantic import BaseModel


class AdminProjectCreate(BaseModel):
    """Project creation schema for admin API (company_id comes from URL)."""
    name: str
    description: Optional[str] = None
    type: Optional[str] = None
    status: Optional[str] = "active"


class AdminDashboardCreate(BaseModel):
    """Dashboard creation schema for admin API (project_id comes from URL)."""
    title: str
    description: Optional[str] = None


class AdminSessionCreate(BaseModel):
    """Session creation schema for admin API (dashboard_id comes from URL)."""
    name: str
    data: Optional[dict] = None