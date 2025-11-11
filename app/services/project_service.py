"""Project service for database operations."""

from typing import List, Optional
from sqlalchemy.orm import Session
from ..models.database_models import Project
from ..schemas.admin_schemas import AdminProjectCreate


class ProjectService:
    """Service for project-related database operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_project(self, company_id: int, project_data: AdminProjectCreate) -> Project:
        """Create a new project under a company."""
        project_dict = project_data.dict()
        project_dict['company_id'] = company_id
        project = Project(**project_dict)
        self.db.add(project)
        self.db.commit()
        self.db.refresh(project)
        return project
    
    def get_projects_by_company(self, company_id: int) -> List[Project]:
        """Get all projects for a company."""
        return self.db.query(Project).filter(Project.company_id == company_id).all()
    
    def get_project_by_id(self, project_id: int) -> Optional[Project]:
        """Get project by ID."""
        return self.db.query(Project).filter(Project.id == project_id).first()