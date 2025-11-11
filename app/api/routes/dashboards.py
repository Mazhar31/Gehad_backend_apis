"""Admin CRUD API routes for dashboards."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...core.database import get_db
from ...schemas.dashboard_schema import Dashboard as DashboardSchema
from ...schemas.admin_schemas import AdminDashboardCreate
from ...services.auth_service import require_permission
from ...services.dashboard_service import DashboardService
from ...services.project_service import ProjectService

router = APIRouter(prefix="/dashboards", tags=["admin-dashboards"])


@router.post("/{project_id}", response_model=DashboardSchema, status_code=status.HTTP_201_CREATED)
def create_dashboard(
    project_id: int,
    dashboard: AdminDashboardCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("dashboards", "create"))
):
    """Create a dashboard under a project (Admin only)."""
    try:
        # Verify project exists
        project_service = ProjectService(db)
        if not project_service.get_project_by_id(project_id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        dashboard_service = DashboardService(db)
        return dashboard_service.create_dashboard(project_id, dashboard)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create dashboard: {str(e)}"
        )


@router.get("/{project_id}", response_model=List[DashboardSchema])
def get_dashboards(
    project_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("dashboards", "read"))
):
    """List all dashboards under a project (Admin only)."""
    # Verify project exists
    project_service = ProjectService(db)
    if not project_service.get_project_by_id(project_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    
    dashboard_service = DashboardService(db)
    return dashboard_service.get_dashboards_by_project(project_id)