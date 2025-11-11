"""Admin CRUD API routes for projects."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...core.database import get_db
from ...schemas.project_schema import Project as ProjectSchema
from ...schemas.admin_schemas import AdminProjectCreate
from ...services.auth_service import require_permission
from ...services.project_service import ProjectService
from ...services.company_service import CompanyService

router = APIRouter(prefix="/projects", tags=["admin-projects"])


@router.post("/{company_id}", response_model=ProjectSchema, status_code=status.HTTP_201_CREATED)
def create_project(
    company_id: int,
    project: AdminProjectCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("projects", "create"))
):
    """Create a new project under a company (Admin only)."""
    try:
        # Verify company exists
        company_service = CompanyService(db)
        if not company_service.get_company_by_id(company_id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Company not found"
            )
        
        project_service = ProjectService(db)
        return project_service.create_project(company_id, project)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create project: {str(e)}"
        )


@router.get("/{company_id}", response_model=List[ProjectSchema])
def get_projects(
    company_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("projects", "read"))
):
    """List all projects under a company (Admin only)."""
    # Verify company exists
    company_service = CompanyService(db)
    if not company_service.get_company_by_id(company_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )
    
    project_service = ProjectService(db)
    return project_service.get_projects_by_company(company_id)