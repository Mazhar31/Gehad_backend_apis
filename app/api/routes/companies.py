"""Admin CRUD API routes for companies."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...core.database import get_db
from ...schemas.company_schema import Company as CompanySchema, CompanyCreate
from ...services.auth_service import require_permission
from ...services.company_service import CompanyService

router = APIRouter(prefix="/companies", tags=["admin-companies"])


@router.post("/", response_model=CompanySchema, status_code=status.HTTP_201_CREATED)
def create_company(
    company: CompanyCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("companies", "create"))
):
    """Create a new company (Admin only)."""
    try:
        service = CompanyService(db)
        return service.create_company(company)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create company: {str(e)}"
        )


@router.get("/", response_model=List[CompanySchema])
def get_companies(
    db: Session = Depends(get_db),
    current_user = Depends(require_permission("companies", "read"))
):
    """List all companies (Admin only)."""
    service = CompanyService(db)
    return service.get_companies()