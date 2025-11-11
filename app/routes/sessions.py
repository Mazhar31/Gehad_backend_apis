"""Session CRUD routes."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session as DBSession
from ..core.database import get_db
from ..schemas.session_schema import Session as SessionSchema, SessionCreate, SessionUpdate
from ..services.auth_service import require_permission, get_current_user
from ..services.data_service import DataService

router = APIRouter(prefix="/sessions", tags=["sessions"])


@router.post("/", response_model=SessionSchema, status_code=status.HTTP_201_CREATED)
def create_session(
    session: SessionCreate,
    db: DBSession = Depends(get_db),
    current_user = Depends(require_permission("sessions", "create"))
):
    """Create a new session."""
    try:
        data_service = DataService(db)
        
        # Check if dashboard exists and user has access
        dashboard = data_service.get_dashboard(session.dashboard_id)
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
        
        return data_service.create_session(session)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create session: {str(e)}"
        )


@router.get("/", response_model=List[SessionSchema])
def get_sessions(
    dashboard_id: Optional[int] = Query(None, description="Filter by dashboard ID"),
    skip: int = 0,
    limit: int = 100,
    db: DBSession = Depends(get_db),
    current_user = Depends(require_permission("sessions", "read"))
):
    """Get all sessions with optional filters."""
    data_service = DataService(db)
    
    # Check dashboard access if filtering by dashboard_id
    if dashboard_id:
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
    
    return data_service.get_sessions(dashboard_id=dashboard_id, skip=skip, limit=limit)


@router.get("/{session_id}", response_model=SessionSchema)
def get_session(
    session_id: int,
    db: DBSession = Depends(get_db),
    current_user = Depends(require_permission("sessions", "read"))
):
    """Get session by ID."""
    data_service = DataService(db)
    session = data_service.get_session(session_id)
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found"
        )
    
    # Check company access through dashboard and project
    dashboard = data_service.get_dashboard(session.dashboard_id)
    if dashboard:
        project = data_service.get_project(dashboard.project_id)
        if project and not data_service.check_company_access(current_user, project.company_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to this company's resources"
            )
    
    return session


@router.put("/{session_id}", response_model=SessionSchema)
def update_session(
    session_id: int,
    session_update: SessionUpdate,
    db: DBSession = Depends(get_db),
    current_user = Depends(require_permission("sessions", "update"))
):
    """Update session."""
    try:
        data_service = DataService(db)
        session = data_service.get_session(session_id)
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Session not found"
            )
        
        # Check company access through dashboard and project
        dashboard = data_service.get_dashboard(session.dashboard_id)
        if dashboard:
            project = data_service.get_project(dashboard.project_id)
            if project and not data_service.check_company_access(current_user, project.company_id):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Access denied to this company's resources"
                )
        
        updated_session = data_service.update_session(session_id, session_update)
        return updated_session
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update session: {str(e)}"
        )


@router.delete("/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_session(
    session_id: int,
    db: DBSession = Depends(get_db),
    current_user = Depends(require_permission("sessions", "delete"))
):
    """Delete session."""
    data_service = DataService(db)
    session = data_service.get_session(session_id)
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found"
        )
    
    # Check company access through dashboard and project
    dashboard = data_service.get_dashboard(session.dashboard_id)
    if dashboard:
        project = data_service.get_project(dashboard.project_id)
        if project and not data_service.check_company_access(current_user, project.company_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to this company's resources"
            )
    
    data_service.delete_session(session_id)