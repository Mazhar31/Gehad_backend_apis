"""Project CRUD routes."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..schemas.project_schema import Project as ProjectSchema, ProjectCreate, ProjectUpdate
from ..schemas.dashboard_schema import Dashboard as DashboardSchema
from ..services.auth_service import require_permission, get_current_user
from ..services.data_service import DataService

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("/", response_model=ProjectSchema, status_code=status.HTTP_201_CREATED)
def create_project(
    project: ProjectCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("projects", "create"))
):
    """Create a new project."""
    try:
        data_service = DataService(db)
        
        # Check company access for Company Users
        if not data_service.check_company_access(current_user, project.company_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to this company's resources"
            )
        
        return data_service.create_project(project)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create project: {str(e)}"
        )


@router.get("/", response_model=List[ProjectSchema])
def get_projects(
    company_id: Optional[int] = Query(None, description="Filter by company ID"),
    status: Optional[str] = Query(None, description="Filter by status"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("projects", "read"))
):
    """Get all projects with optional filters."""
    data_service = DataService(db)
    
    # For Company Users, filter by their company
    if current_user.company_id and not company_id:
        company_id = current_user.company_id
    elif company_id and not data_service.check_company_access(current_user, company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this company's resources"
        )
    
    return data_service.get_projects(company_id=company_id, status=status, skip=skip, limit=limit)


@router.get("/{project_id}", response_model=ProjectSchema)
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("projects", "read"))
):
    """Get project by ID."""
    data_service = DataService(db)
    project = data_service.get_project(project_id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    # Check company access
    if not data_service.check_company_access(current_user, project.company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this company's resources"
        )
    
    return project


@router.put("/{project_id}", response_model=ProjectSchema)
def update_project(
    project_id: int,
    project_update: ProjectUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("projects", "update"))
):
    """Update project."""
    try:
        data_service = DataService(db)
        project = data_service.get_project(project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        # Check company access
        if not data_service.check_company_access(current_user, project.company_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to this company's resources"
            )
        
        updated_project = data_service.update_project(project_id, project_update)
        return updated_project
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update project: {str(e)}"
        )


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("projects", "delete"))
):
    """Delete project."""
    data_service = DataService(db)
    project = data_service.get_project(project_id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    # Check company access
    if not data_service.check_company_access(current_user, project.company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this company's resources"
        )
    
    data_service.delete_project(project_id)


@router.get("/{project_id}/dashboards", response_model=List[DashboardSchema])
def get_project_dashboards(
    project_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get all dashboards for a project."""
    data_service = DataService(db)
    project = data_service.get_project(project_id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    # Check company access
    if not data_service.check_company_access(current_user, project.company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this company's resources"
        )
    
    return data_service.get_dashboards(project_id=project_id)