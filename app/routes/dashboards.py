"""Dashboard CRUD routes."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..schemas.dashboard_schema import Dashboard as DashboardSchema, DashboardCreate, DashboardUpdate
from ..schemas.session_schema import Session as SessionSchema
from ..services.auth_service import require_permission, get_current_user
from ..services.data_service import DataService

router = APIRouter(prefix="/dashboards", tags=["dashboards"])


@router.post("/", response_model=DashboardSchema, status_code=status.HTTP_201_CREATED)
def create_dashboard(
    dashboard: DashboardCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("dashboards", "create"))
):
    """Create a new dashboard."""
    try:
        data_service = DataService(db)
        
        # Check if project exists and user has access
        project = data_service.get_project(dashboard.project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        if not data_service.check_company_access(current_user, project.company_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to this company's resources"
            )
        
        return data_service.create_dashboard(dashboard)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create dashboard: {str(e)}"
        )


@router.get("/", response_model=List[DashboardSchema])
def get_dashboards(
    project_id: Optional[int] = Query(None, description="Filter by project ID"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("dashboards", "read"))
):
    """Get all dashboards with optional filters."""
    data_service = DataService(db)
    
    # Check project access if filtering by project_id
    if project_id:
        project = data_service.get_project(project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        if not data_service.check_company_access(current_user, project.company_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to this company's resources"
            )
    
    return data_service.get_dashboards(project_id=project_id, skip=skip, limit=limit)


@router.get("/{dashboard_id}", response_model=DashboardSchema)
def get_dashboard(
    dashboard_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("dashboards", "read"))
):
    """Get dashboard by ID."""
    data_service = DataService(db)
    dashboard = data_service.get_dashboard(dashboard_id)
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dashboard not found"
        )
    
    # Check company access through project
    project = data_service.get_project(dashboard.project_id)
    if project and not data_service.check_company_access(current_user, project.company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this company's resources"
        )
    
    return dashboard


@router.put("/{dashboard_id}", response_model=DashboardSchema)
def update_dashboard(
    dashboard_id: int,
    dashboard_update: DashboardUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("dashboards", "update"))
):
    """Update dashboard."""
    try:
        data_service = DataService(db)
        dashboard = data_service.get_dashboard(dashboard_id)
        if not dashboard:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Dashboard not found"
            )
        
        # Check company access through project
        project = data_service.get_project(dashboard.project_id)
        if project and not data_service.check_company_access(current_user, project.company_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to this company's resources"
            )
        
        updated_dashboard = data_service.update_dashboard(dashboard_id, dashboard_update)
        return updated_dashboard
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update dashboard: {str(e)}"
        )


@router.delete("/{dashboard_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_dashboard(
    dashboard_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("dashboards", "delete"))
):
    """Delete dashboard."""
    data_service = DataService(db)
    dashboard = data_service.get_dashboard(dashboard_id)
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dashboard not found"
        )
    
    # Check company access through project
    project = data_service.get_project(dashboard.project_id)
    if project and not data_service.check_company_access(current_user, project.company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this company's resources"
        )
    
    data_service.delete_dashboard(dashboard_id)


@router.get("/{dashboard_id}/sessions", response_model=List[SessionSchema])
def get_dashboard_sessions(
    dashboard_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get all sessions for a dashboard."""
    data_service = DataService(db)
    dashboard = data_service.get_dashboard(dashboard_id)
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dashboard not found"
        )
    
    # Check company access through project
    project = data_service.get_project(dashboard.project_id)
    if project and not data_service.check_company_access(current_user, project.company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this company's resources"
        )
    
    return data_service.get_sessions(dashboard_id=dashboard_id)