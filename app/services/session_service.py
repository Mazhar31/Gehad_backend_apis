"""Session service for database operations."""

from typing import List, Optional
from sqlalchemy.orm import Session as DBSession
from ..models.database_models import Session
from ..schemas.admin_schemas import AdminSessionCreate


class SessionService:
    """Service for session-related database operations."""
    
    def __init__(self, db: DBSession):
        self.db = db
    
    def create_session(self, dashboard_id: int, session_data: AdminSessionCreate) -> Session:
        """Create a new session under a dashboard."""
        session_dict = session_data.dict()
        session_dict['dashboard_id'] = dashboard_id
        session = Session(**session_dict)
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)
        return session
    
    def get_sessions_by_dashboard(self, dashboard_id: int) -> List[Session]:
        """Get all sessions for a dashboard."""
        return self.db.query(Session).filter(Session.dashboard_id == dashboard_id).all()
    
    def get_session_by_id(self, session_id: int) -> Optional[Session]:
        """Get session by ID."""
        return self.db.query(Session).filter(Session.id == session_id).first()