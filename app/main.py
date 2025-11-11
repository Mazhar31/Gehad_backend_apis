"""Main FastAPI application for KPI Dashboard Backend."""

import logging
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from .core.config import settings
from .core.database import engine, Base, check_database_connection
from .models import database_models  # Import models so SQLAlchemy knows about them
from .routes import companies, projects, dashboards, sessions, users, roles
from .api.routes import companies as admin_companies, projects as admin_projects, dashboards as admin_dashboards, sessions as admin_sessions
from .services.init_service import initialize_database

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title=settings.project_name,
    description="Backend API for KPI Dashboard Management System",
    version="1.0.0"
)

# Include routers with API versioning
app.include_router(companies.router, prefix="/api/v1")
app.include_router(projects.router, prefix="/api/v1")
# app.include_router(dashboards.router, prefix="/api/v1")
app.include_router(sessions.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.include_router(roles.router, prefix="/api/v1")

# Include admin API routes
app.include_router(admin_companies.router, prefix="/admin")
app.include_router(admin_projects.router, prefix="/admin")
app.include_router(admin_dashboards.router, prefix="/admin")
app.include_router(admin_sessions.router, prefix="/admin")


@app.on_event("startup")
async def startup_event():
    """Initialize database on application startup."""
    logger.info("Starting KPI Dashboard Backend...")
    
    # Create database tables
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created successfully")
    
    # Initialize default data
    initialize_database()
    logger.info("Database initialized with default data")


@app.get("/")
async def root():
    """Root endpoint returning welcome message."""
    return {"message": "KPI Dashboard Backend running"}


@app.get("/health")
async def health_check():
    """
    Health check endpoint that verifies database connection.
    
    Returns:
        dict: Status information
        
    Raises:
        HTTPException: If database connection fails
    """
    try:
        # Check database connection
        is_connected = check_database_connection()
        
        if not is_connected:
            raise HTTPException(
                status_code=503,
                detail="Database connection failed"
            )
        
        return {"status": "ok"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(
            status_code=500,
            detail="Internal server error during health check"
        )


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler for unhandled errors."""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )