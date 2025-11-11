"""Pydantic schemas for request/response validation."""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


# Company schemas
class CompanyBase(BaseModel):
    name: str
    description: Optional[str] = None


class CompanyCreate(CompanyBase):
    pass


class Company(CompanyBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# Project schemas
class ProjectBase(BaseModel):
    name: str
    description: Optional[str] = None


class ProjectCreate(ProjectBase):
    company_id: int


class Project(ProjectBase):
    id: int
    company_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# Dashboard schemas
class DashboardBase(BaseModel):
    title: str
    description: Optional[str] = None


class DashboardCreate(DashboardBase):
    project_id: int


class Dashboard(DashboardBase):
    id: int
    project_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# Session schemas
class SessionBase(BaseModel):
    name: str
    data: Optional[str] = None


class SessionCreate(SessionBase):
    dashboard_id: int


class Session(SessionBase):
    id: int
    dashboard_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# User schemas
class UserBase(BaseModel):
    email: str
    name: str
    role: str


class UserCreate(UserBase):
    pass


class User(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True