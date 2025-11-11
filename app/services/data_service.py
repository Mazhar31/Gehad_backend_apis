"""Data service abstraction layer for database operations."""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_
from ..models.database_models import Company, Project, Dashboard, Session as DBSession, User, Role
from ..schemas import company_schema, project_schema, dashboard_schema, session_schema, user_schema, role_schema


class DataService:
    """Abstraction layer for data operations - easily replaceable with Firestore later."""
    
    def __init__(self, db: Session):
        self.db = db
    
    # Company operations
    def create_company(self, company: company_schema.CompanyCreate) -> Company:
        db_company = Company(**company.model_dump())
        self.db.add(db_company)
        self.db.commit()
        self.db.refresh(db_company)
        return db_company
    
    def get_company(self, company_id: int) -> Optional[Company]:
        return self.db.query(Company).filter(Company.id == company_id).first()
    
    def get_companies(self, skip: int = 0, limit: int = 100) -> List[Company]:
        return self.db.query(Company).offset(skip).limit(limit).all()
    
    def update_company(self, company_id: int, company_update: company_schema.CompanyUpdate) -> Optional[Company]:
        company = self.get_company(company_id)
        if not company:
            return None
        
        update_data = company_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(company, field, value)
        
        self.db.commit()
        self.db.refresh(company)
        return company
    
    def delete_company(self, company_id: int) -> bool:
        company = self.get_company(company_id)
        if not company:
            return False
        
        self.db.delete(company)
        self.db.commit()
        return True
    
    # Project operations
    def create_project(self, project: project_schema.ProjectCreate) -> Project:
        db_project = Project(**project.model_dump())
        self.db.add(db_project)
        self.db.commit()
        self.db.refresh(db_project)
        return db_project
    
    def get_project(self, project_id: int) -> Optional[Project]:
        return self.db.query(Project).filter(Project.id == project_id).first()
    
    def get_projects(self, company_id: Optional[int] = None, status: Optional[str] = None, skip: int = 0, limit: int = 100) -> List[Project]:
        query = self.db.query(Project)
        
        if company_id:
            query = query.filter(Project.company_id == company_id)
        if status:
            query = query.filter(Project.status == status)
        
        return query.offset(skip).limit(limit).all()
    
    def update_project(self, project_id: int, project_update: project_schema.ProjectUpdate) -> Optional[Project]:
        project = self.get_project(project_id)
        if not project:
            return None
        
        update_data = project_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(project, field, value)
        
        self.db.commit()
        self.db.refresh(project)
        return project
    
    def delete_project(self, project_id: int) -> bool:
        project = self.get_project(project_id)
        if not project:
            return False
        
        self.db.delete(project)
        self.db.commit()
        return True
    
    # Dashboard operations
    def create_dashboard(self, dashboard: dashboard_schema.DashboardCreate) -> Dashboard:
        db_dashboard = Dashboard(**dashboard.model_dump())
        self.db.add(db_dashboard)
        self.db.commit()
        self.db.refresh(db_dashboard)
        return db_dashboard
    
    def get_dashboard(self, dashboard_id: int) -> Optional[Dashboard]:
        return self.db.query(Dashboard).filter(Dashboard.id == dashboard_id).first()
    
    def get_dashboards(self, project_id: Optional[int] = None, skip: int = 0, limit: int = 100) -> List[Dashboard]:
        query = self.db.query(Dashboard)
        
        if project_id:
            query = query.filter(Dashboard.project_id == project_id)
        
        return query.offset(skip).limit(limit).all()
    
    def update_dashboard(self, dashboard_id: int, dashboard_update: dashboard_schema.DashboardUpdate) -> Optional[Dashboard]:
        dashboard = self.get_dashboard(dashboard_id)
        if not dashboard:
            return None
        
        update_data = dashboard_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(dashboard, field, value)
        
        self.db.commit()
        self.db.refresh(dashboard)
        return dashboard
    
    def delete_dashboard(self, dashboard_id: int) -> bool:
        dashboard = self.get_dashboard(dashboard_id)
        if not dashboard:
            return False
        
        self.db.delete(dashboard)
        self.db.commit()
        return True
    
    # Session operations
    def create_session(self, session: session_schema.SessionCreate) -> DBSession:
        db_session = DBSession(**session.model_dump())
        self.db.add(db_session)
        self.db.commit()
        self.db.refresh(db_session)
        return db_session
    
    def get_session(self, session_id: int) -> Optional[DBSession]:
        return self.db.query(DBSession).filter(DBSession.id == session_id).first()
    
    def get_sessions(self, dashboard_id: Optional[int] = None, skip: int = 0, limit: int = 100) -> List[DBSession]:
        query = self.db.query(DBSession)
        
        if dashboard_id:
            query = query.filter(DBSession.dashboard_id == dashboard_id)
        
        return query.offset(skip).limit(limit).all()
    
    def update_session(self, session_id: int, session_update: session_schema.SessionUpdate) -> Optional[DBSession]:
        session = self.get_session(session_id)
        if not session:
            return None
        
        update_data = session_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(session, field, value)
        
        self.db.commit()
        self.db.refresh(session)
        return session
    
    def delete_session(self, session_id: int) -> bool:
        session = self.get_session(session_id)
        if not session:
            return False
        
        self.db.delete(session)
        self.db.commit()
        return True
    
    # User operations
    def create_user(self, user: user_schema.UserCreate) -> User:
        # Check if email already exists
        existing_user = self.db.query(User).filter(User.email == user.email).first()
        if existing_user:
            raise ValueError("Email already registered")
        
        db_user = User(**user.model_dump())
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    
    def get_user(self, user_id: int) -> Optional[User]:
        return self.db.query(User).filter(User.id == user_id).first()
    
    def get_users(self, company_id: Optional[int] = None, role_id: Optional[int] = None, skip: int = 0, limit: int = 100) -> List[User]:
        query = self.db.query(User)
        
        if company_id:
            query = query.filter(User.company_id == company_id)
        if role_id:
            query = query.filter(User.role_id == role_id)
        
        return query.offset(skip).limit(limit).all()
    
    def update_user(self, user_id: int, user_update: user_schema.UserUpdate) -> Optional[User]:
        user = self.get_user(user_id)
        if not user:
            return None
        
        # Check email uniqueness if email is being updated
        if user_update.email and user_update.email != user.email:
            existing_user = self.db.query(User).filter(User.email == user_update.email).first()
            if existing_user:
                raise ValueError("Email already registered")
        
        update_data = user_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)
        
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def delete_user(self, user_id: int) -> bool:
        user = self.get_user(user_id)
        if not user:
            return False
        
        self.db.delete(user)
        self.db.commit()
        return True
    
    # Role operations
    def create_role(self, role: role_schema.RoleCreate) -> Role:
        db_role = Role(**role.model_dump())
        self.db.add(db_role)
        self.db.commit()
        self.db.refresh(db_role)
        return db_role
    
    def get_role(self, role_id: int) -> Optional[Role]:
        return self.db.query(Role).filter(Role.id == role_id).first()
    
    def get_roles(self, skip: int = 0, limit: int = 100) -> List[Role]:
        return self.db.query(Role).offset(skip).limit(limit).all()
    
    def update_role(self, role_id: int, role_update: role_schema.RoleUpdate) -> Optional[Role]:
        role = self.get_role(role_id)
        if not role:
            return None
        
        update_data = role_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(role, field, value)
        
        self.db.commit()
        self.db.refresh(role)
        return role
    
    def delete_role(self, role_id: int) -> bool:
        role = self.get_role(role_id)
        if not role:
            return False
        
        self.db.delete(role)
        self.db.commit()
        return True
    
    # Company access validation
    def check_company_access(self, user: User, company_id: int) -> bool:
        """Check if user has access to company resources."""
        role = self.db.query(Role).filter(Role.id == user.role_id).first()
        if not role:
            return False
        
        # Admin and Super User have access to all companies
        if role.name in ["Admin", "Super User"]:
            return True
        
        # Company User can only access their own company
        return user.company_id == company_id