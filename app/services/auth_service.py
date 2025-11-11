"""Authentication and authorization service."""

from typing import Optional, List
from fastapi import HTTPException, Depends, status, Header
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..models.database_models import User, Role, Company
from ..schemas.user_schema import UserWithRole


class AuthService:
    """Service for handling authentication and authorization."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """Get user by ID."""
        return self.db.query(User).filter(User.id == user_id).first()
    
    def get_user_with_role(self, user_id: int) -> Optional[UserWithRole]:
        """Get user with role and company information."""
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            return None
        
        role = self.db.query(Role).filter(Role.id == user.role_id).first()
        company = None
        if user.company_id:
            company = self.db.query(Company).filter(Company.id == user.company_id).first()
        
        return UserWithRole(
            id=user.id,
            email=user.email,
            name=user.name,
            role_id=user.role_id,
            company_id=user.company_id,
            created_at=user.created_at,
            role_name=role.name if role else None,
            company_name=company.name if company else None
        )
    
    def check_permission(self, user: User, resource: str, action: str) -> bool:
        """Check if user has permission for specific resource and action."""
        role = self.db.query(Role).filter(Role.id == user.role_id).first()
        if not role:
            return False
        
        # Admin has full access
        if role.name == "Admin":
            return True
        
        # Super User has elevated permissions
        if role.name == "Super User":
            return True
        
        # Company User has limited access
        if role.name == "Company User":
            # Can only access resources related to their company
            if resource in ["companies", "projects", "dashboards", "sessions"]:
                return action in ["read", "create", "update"]
            if resource == "users":
                return action == "read"
        
        return False
    
    def check_company_access(self, user: User, company_id: int) -> bool:
        """Check if user has access to specific company resources."""
        role = self.db.query(Role).filter(Role.id == user.role_id).first()
        if not role:
            return False
        
        # Admin and Super User have access to all companies
        if role.name in ["Admin", "Super User"]:
            return True
        
        # Company User can only access their own company
        if role.name == "Company User":
            return user.company_id == company_id
        
        return False


# Dependency to get current user (mock authentication via headers)
async def get_current_user(
    x_role: str = Header(default="Admin", alias="X-Role"),
    x_user_id: int = Header(default=1, alias="X-User-ID"),
    x_company_id: Optional[int] = Header(default=None, alias="X-Company-ID"),
    db: Session = Depends(get_db)
) -> User:
    """
    Mock authentication using headers.
    In production, this would validate JWT token or session.
    """
    # For mock authentication, create/get user based on headers
    user = db.query(User).filter(User.id == x_user_id).first()
    
    if not user:
        # Get role by name
        role = db.query(Role).filter(Role.name == x_role).first()
        if not role:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Invalid role: {x_role}"
            )
        
        # Create mock user
        user = User(
            email=f"user{x_user_id}@example.com",
            name=f"Mock {x_role} User",
            role_id=role.id,
            company_id=x_company_id
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    
    return user


# Dependency to check permissions
def require_permission(resource: str, action: str):
    """Decorator factory for checking permissions."""
    def permission_checker(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        auth_service = AuthService(db)
        if not auth_service.check_permission(current_user, resource, action):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Insufficient permissions for {action} on {resource}"
            )
        return current_user
    
    return permission_checker


# Dependency to check company access
def require_company_access(company_id: int):
    """Check if user has access to specific company."""
    def company_access_checker(
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        auth_service = AuthService(db)
        if not auth_service.check_company_access(current_user, company_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to this company's resources"
            )
        return current_user
    
    return company_access_checker