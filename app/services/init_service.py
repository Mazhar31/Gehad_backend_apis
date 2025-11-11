"""Database initialization service."""

from sqlalchemy.orm import Session
from ..models.database_models import Role, User, Company
# SessionLocal will be imported in the initialize_database function


def init_default_roles(db: Session):
    """Initialize default roles if they don't exist."""
    roles_data = [
        {
            "name": "Admin",
            "permissions": {
                "companies": ["create", "read", "update", "delete"],
                "projects": ["create", "read", "update", "delete"],
                "dashboards": ["create", "read", "update", "delete"],
                "sessions": ["create", "read", "update", "delete"],
                "users": ["create", "read", "update", "delete"],
                "roles": ["create", "read", "update", "delete"]
            }
        },
        {
            "name": "Super User",
            "permissions": {
                "companies": ["read"],
                "projects": ["create", "read", "update"],
                "dashboards": ["create", "read", "update"],
                "sessions": ["create", "read", "update"],
                "users": ["read"],
                "roles": ["read"]
            }
        },
        {
            "name": "Company User",
            "permissions": {
                "companies": ["read"],
                "projects": ["read"],
                "dashboards": ["create", "read", "update"],
                "sessions": ["create", "read", "update"],
                "users": ["read"],
                "roles": ["read"]
            }
        }
    ]
    
    for role_data in roles_data:
        existing_role = db.query(Role).filter(Role.name == role_data["name"]).first()
        if not existing_role:
            role = Role(**role_data)
            db.add(role)
    
    db.commit()


def init_default_admin(db: Session):
    """Initialize default admin user if it doesn't exist."""
    admin_role = db.query(Role).filter(Role.name == "Admin").first()
    if not admin_role:
        return
    
    existing_admin = db.query(User).filter(User.email == "admin@example.com").first()
    if not existing_admin:
        admin_user = User(
            email="admin@example.com",
            name="System Administrator",
            role_id=admin_role.id
        )
        db.add(admin_user)
        db.commit()


def init_sample_data(db: Session):
    """Initialize sample data for testing."""
    # Create sample company
    existing_company = db.query(Company).filter(Company.name == "Sample Tech Corp").first()
    if not existing_company:
        company = Company(
            name="Sample Tech Corp",
            description="A sample technology company for testing"
        )
        db.add(company)
        db.commit()
        db.refresh(company)
        
        # Create sample company user
        company_user_role = db.query(Role).filter(Role.name == "Company User").first()
        if company_user_role:
            company_user = User(
                email="user@sampletech.com",
                name="Company User",
                role_id=company_user_role.id,
                company_id=company.id
            )
            db.add(company_user)
            db.commit()


def initialize_database():
    """Initialize database with default data."""
    from ..core.database import SessionLocal
    db = SessionLocal()
    try:
        init_default_roles(db)
        init_default_admin(db)
        init_sample_data(db)
        print("Database initialized successfully with default data")
    except Exception as e:
        print(f"Error initializing database: {e}")
        db.rollback()
    finally:
        db.close()