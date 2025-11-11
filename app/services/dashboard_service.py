"""Dashboard service for database operations."""

from typing import List, Optional
from sqlalchemy.orm import Session
from ..models.database_models import Dashboard
from ..schemas.admin_schemas import AdminDashboardCreate


class DashboardService:
    """Service for dashboard-related database operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_dashboard(self, project_id: int, dashboard_data: AdminDashboardCreate) -> Dashboard:
        """Create a new dashboard under a project."""
        dashboard_dict = dashboard_data.dict()
        dashboard_dict['project_id'] = project_id
        dashboard = Dashboard(**dashboard_dict)
        self.db.add(dashboard)
        self.db.commit()
        self.db.refresh(dashboard)
        return dashboard
    
    def get_dashboards_by_project(self, project_id: int) -> List[Dashboard]:
        """Get all dashboards for a project."""
        return self.db.query(Dashboard).filter(Dashboard.project_id == project_id).all()
    
    def get_dashboard_by_id(self, dashboard_id: int) -> Optional[Dashboard]:
        """Get dashboard by ID."""
        return self.db.query(Dashboard).filter(Dashboard.id == dashboard_id).first()