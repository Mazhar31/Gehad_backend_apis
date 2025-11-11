"""User CRUD routes."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..schemas.user_schema import User as UserSchema, UserCreate, UserUpdate, UserWithRole
from ..services.auth_service import require_permission, get_current_user, AuthService
from ..services.data_service import DataService

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserSchema, status_code=status.HTTP_201_CREATED)
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("users", "create"))
):
    """Create a new user."""
    try:
        data_service = DataService(db)
        return data_service.create_user(user)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create user: {str(e)}"
        )


@router.get("/", response_model=List[UserWithRole])
def get_users(
    company_id: Optional[int] = Query(None, description="Filter by company ID"),
    role_id: Optional[int] = Query(None, description="Filter by role ID"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("users", "read"))
):
    """Get all users with optional filters."""
    data_service = DataService(db)
    auth_service = AuthService(db)
    
    # For Company Users, filter by their company
    if current_user.company_id and not company_id:
        company_id = current_user.company_id
    elif company_id and not data_service.check_company_access(current_user, company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this company's resources"
        )
    
    users = data_service.get_users(company_id=company_id, role_id=role_id, skip=skip, limit=limit)
    
    # Convert to UserWithRole
    users_with_role = []
    for user in users:
        user_with_role = auth_service.get_user_with_role(user.id)
        if user_with_role:
            users_with_role.append(user_with_role)
    
    return users_with_role


@router.get("/{user_id}", response_model=UserWithRole)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("users", "read"))
):
    """Get user by ID."""
    auth_service = AuthService(db)
    data_service = DataService(db)
    
    user = auth_service.get_user_with_role(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Check company access for Company Users
    if user.company_id and not data_service.check_company_access(current_user, user.company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this user"
        )
    
    return user


@router.put("/{user_id}", response_model=UserSchema)
def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("users", "update"))
):
    """Update user."""
    try:
        data_service = DataService(db)
        
        # Check if user exists and access permissions
        existing_user = data_service.get_user(user_id)
        if not existing_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Check company access for Company Users
        if existing_user.company_id and not data_service.check_company_access(current_user, existing_user.company_id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied to this user"
            )
        
        updated_user = data_service.update_user(user_id, user_update)
        return updated_user
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update user: {str(e)}"
        )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("users", "delete"))
):
    """Delete user."""
    data_service = DataService(db)
    
    # Check if user exists and access permissions
    existing_user = data_service.get_user(user_id)
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Check company access for Company Users
    if existing_user.company_id and not data_service.check_company_access(current_user, existing_user.company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this user"
        )
    
    data_service.delete_user(user_id)


@router.get("/me/profile", response_model=UserWithRole)
def get_current_user_profile(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get current user's profile."""
    auth_service = AuthService(db)
    user_profile = auth_service.get_user_with_role(current_user.id)
    if not user_profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User profile not found"
        )
    return user_profile