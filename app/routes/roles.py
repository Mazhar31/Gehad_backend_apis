"""Role CRUD routes."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..schemas.role_schema import Role as RoleSchema, RoleCreate, RoleUpdate
from ..services.auth_service import require_permission
from ..services.data_service import DataService

router = APIRouter(prefix="/roles", tags=["roles"])


@router.post("/", response_model=RoleSchema, status_code=status.HTTP_201_CREATED)
def create_role(
    role: RoleCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("roles", "create"))
):
    """Create a new role."""
    try:
        data_service = DataService(db)
        return data_service.create_role(role)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create role: {str(e)}"
        )


@router.get("/", response_model=List[RoleSchema])
def get_roles(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("roles", "read"))
):
    """Get all roles."""
    data_service = DataService(db)
    return data_service.get_roles(skip=skip, limit=limit)


@router.get("/{role_id}", response_model=RoleSchema)
def get_role(
    role_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("roles", "read"))
):
    """Get role by ID."""
    data_service = DataService(db)
    role = data_service.get_role(role_id)
    if not role:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )
    return role


@router.put("/{role_id}", response_model=RoleSchema)
def update_role(
    role_id: int,
    role_update: RoleUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("roles", "update"))
):
    """Update role."""
    try:
        data_service = DataService(db)
        role = data_service.update_role(role_id, role_update)
        if not role:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Role not found"
            )
        return role
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update role: {str(e)}"
        )


@router.delete("/{role_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_role(
    role_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("roles", "delete"))
):
    """Delete role."""
    data_service = DataService(db)
    success = data_service.delete_role(role_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )