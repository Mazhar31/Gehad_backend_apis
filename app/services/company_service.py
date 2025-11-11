"""Company service for database operations."""

from typing import List, Optional
from sqlalchemy.orm import Session
from ..models.database_models import Company
from ..schemas.company_schema import CompanyCreate


class CompanyService:
    """Service for company-related database operations."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_company(self, company_data: CompanyCreate) -> Company:
        """Create a new company."""
        company = Company(**company_data.dict())
        self.db.add(company)
        self.db.commit()
        self.db.refresh(company)
        return company
    
    def get_companies(self) -> List[Company]:
        """Get all companies."""
        return self.db.query(Company).all()
    
    def get_company_by_id(self, company_id: int) -> Optional[Company]:
        """Get company by ID."""
        return self.db.query(Company).filter(Company.id == company_id).first()