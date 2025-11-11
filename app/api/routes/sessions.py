"""Admin CRUD API routes for sessions."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session as DBSession
from ...core.database import get_db
from ...schemas.session_schema import Session as SessionSchema
from ...schemas.admin_schemas import AdminSessionCreate
from ...services.auth_service import require_permission
from ...services.session_service import SessionService
from ...services.dashboard_service import DashboardService

router = APIRouter(prefix="/sessions", tags=["admin-sessions"])


@router.post("/{dashboard_id}", response_model=SessionSchema, status_code=status.HTTP_201_CREATED)
def create_session(
    dashboard_id: int,
    session: AdminSessionCreate,
    db: DBSession = Depends(get_db),
    current_user = Depends(require_permission("sessions", "create"))
):
    """Upload or save session metadata under a dashboard (Admin only)."""
    try:
        # Verify dashboard exists
        dashboard_service = DashboardService(db)
        if not dashboard_service.get_dashboard_by_id(dashboard_id):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Dashboard not found"
            )
        
        session_service = SessionService(db)
        return session_service.create_session(dashboard_id, session)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create session: {str(e)}"
        )


@router.get("/{dashboard_id}", response_model=List[SessionSchema])
def get_sessions(
    dashboard_id: int,
    db: DBSession = Depends(get_db),
    current_user = Depends(require_permission("sessions", "read"))
):
    """List all sessions for a dashboard (Admin only)."""
    # Verify dashboard exists
    dashboard_service = DashboardService(db)
    if not dashboard_service.get_dashboard_by_id(dashboard_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Dashboard not found"
        )
    
    session_service = SessionService(db)
    return session_service.get_sessions_by_dashboard(dashboard_id)