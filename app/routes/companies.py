"""Company CRUD routes."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..schemas.company_schema import Company as CompanySchema, CompanyCreate, CompanyUpdate
from ..schemas.project_schema import Project as ProjectSchema
from ..services.auth_service import require_permission, get_current_user
from ..services.data_service import DataService

router = APIRouter(prefix="/companies", tags=["companies"])


@router.post("/", response_model=CompanySchema, status_code=status.HTTP_201_CREATED)
def create_company(
    company: CompanyCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("companies", "create"))
):
    """Create a new company."""
    try:
        data_service = DataService(db)
        return data_service.create_company(company)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create company: {str(e)}"
        )


@router.get("/", response_model=List[CompanySchema])
def get_companies(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("companies", "read"))
):
    """Get all companies."""
    data_service = DataService(db)
    return data_service.get_companies(skip=skip, limit=limit)


@router.get("/{company_id}", response_model=CompanySchema)
def get_company(
    company_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("companies", "read"))
):
    """Get company by ID."""
    data_service = DataService(db)
    company = data_service.get_company(company_id)
    if not company:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )
    return company


@router.put("/{company_id}", response_model=CompanySchema)
def update_company(
    company_id: int,
    company_update: CompanyUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("companies", "update"))
):
    """Update company."""
    try:
        data_service = DataService(db)
        company = data_service.update_company(company_id, company_update)
        if not company:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Company not found"
            )
        return company
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update company: {str(e)}"
        )


@router.delete("/{company_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_company(
    company_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("companies", "delete"))
):
    """Delete company."""
    data_service = DataService(db)
    success = data_service.delete_company(company_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )


@router.get("/{company_id}/projects", response_model=List[ProjectSchema])
def get_company_projects(
    company_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """Get all projects for a company."""
    # Check company access
    data_service = DataService(db)
    if not data_service.check_company_access(current_user, company_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to this company's resources"
        )
    
    return data_service.get_projects(company_id=company_id)