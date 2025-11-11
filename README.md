# KPI Dashboard Backend

FastAPI backend for KPI Dashboard Management System with SQLite database (temporary setup for local development).

## Project Structure

```
app/
├── main.py              # FastAPI application entry point
├── core/
│   ├── config.py        # Configuration settings
│   └── database.py      # SQLAlchemy database setup
├── routes/              # API route handlers
│   ├── companies.py     # Company CRUD operations
│   ├── projects.py      # Project CRUD operations
│   └── dashboards.py    # Dashboard CRUD operations
├── models/              # Database and Pydantic models
│   ├── database_models.py # SQLAlchemy models
│   └── schemas.py       # Pydantic schemas
├── services/            # Business logic services
│   └── data_service.py  # Data abstraction layer
├── middlewares/         # Custom middleware
└── utils/               # Utility functions
```

## Setup Instructions

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   - Update `.env` file if needed:
     ```
     DATABASE_URL=sqlite:///./app.db
     PROJECT_NAME=KPI Dashboard Backend
     ENVIRONMENT=development
     ```

3. **Run the application:**
   ```bash
   uvicorn app.main:app --reload
   ```

## Testing

- **Welcome message:** http://localhost:8000/ → `{"message": "KPI Dashboard Backend running"}`
- **Health check:** http://localhost:8000/health → `{"status": "ok"}` (confirms database connection)
- **API Documentation:** http://localhost:8000/docs (Swagger UI)
- **Comprehensive testing:** `python test_api.py`
- **Admin API testing:** `python test_admin_api.py`
- **cURL examples:** See `curl_examples.md`
- **Admin cURL examples:** See `admin_curl_examples.md`

## Authentication (Mock)

For testing, use these headers in your requests:
- `X-Role`: Admin, Super User, or Company User
- `X-User-ID`: Numeric user ID (e.g., 1)
- `X-Company-ID`: Numeric company ID (optional, for Company Users)

## API Endpoints

### Regular API (All endpoints prefixed with `/api/v1`)
These endpoints support role-based access control for all user types.

### Admin API (All endpoints prefixed with `/admin`)
These endpoints are restricted to Admin users only and provide simplified CRUD operations.

### Companies
- `POST /api/v1/companies/` - Create company
- `GET /api/v1/companies/` - List companies
- `GET /api/v1/companies/{id}` - Get company
- `PUT /api/v1/companies/{id}` - Update company
- `DELETE /api/v1/companies/{id}` - Delete company
- `GET /api/v1/companies/{id}/projects` - Get company projects

### Projects
- `POST /api/v1/projects/` - Create project
- `GET /api/v1/projects/` - List projects (with filters: company_id, status)
- `GET /api/v1/projects/{id}` - Get project
- `PUT /api/v1/projects/{id}` - Update project
- `DELETE /api/v1/projects/{id}` - Delete project
- `GET /api/v1/projects/{id}/dashboards` - Get project dashboards

### Dashboards
- `POST /api/v1/dashboards/` - Create dashboard
- `GET /api/v1/dashboards/` - List dashboards (with filter: project_id)
- `GET /api/v1/dashboards/{id}` - Get dashboard
- `PUT /api/v1/dashboards/{id}` - Update dashboard
- `DELETE /api/v1/dashboards/{id}` - Delete dashboard
- `GET /api/v1/dashboards/{id}/sessions` - Get dashboard sessions

### Sessions (KPI Data Storage)
- `POST /api/v1/sessions/` - Create session with JSON data
- `GET /api/v1/sessions/` - List sessions (with filter: dashboard_id)
- `GET /api/v1/sessions/{id}` - Get session
- `PUT /api/v1/sessions/{id}` - Update session
- `DELETE /api/v1/sessions/{id}` - Delete session

### Users & Roles
- `POST /api/v1/users/` - Create user
- `GET /api/v1/users/` - List users (with filters: company_id, role_id)
- `GET /api/v1/users/{id}` - Get user
- `PUT /api/v1/users/{id}` - Update user
- `DELETE /api/v1/users/{id}` - Delete user
- `GET /api/v1/users/me/profile` - Get current user profile
- `GET /api/v1/roles/` - List roles
- `POST /api/v1/roles/` - Create role
- `GET /api/v1/roles/{id}` - Get role
- `PUT /api/v1/roles/{id}` - Update role
- `DELETE /api/v1/roles/{id}` - Delete role

### Admin API Endpoints (Admin Only)

#### Companies
- `POST /admin/companies/` - Create company
- `GET /admin/companies/` - List all companies

#### Projects
- `POST /admin/projects/{company_id}` - Create project under company
- `GET /admin/projects/{company_id}` - List projects for company

#### Dashboards
- `POST /admin/dashboards/{project_id}` - Create dashboard under project
- `GET /admin/dashboards/{project_id}` - List dashboards for project

#### Sessions
- `POST /admin/sessions/{dashboard_id}` - Create session under dashboard
- `GET /admin/sessions/{dashboard_id}` - List sessions for dashboard

## Features

### Core Infrastructure
- ✅ FastAPI with proper project structure
- ✅ SQLite database with SQLAlchemy ORM
- ✅ Complete CRUD operations for all entities
- ✅ Data service abstraction layer (easily replaceable with Firestore)
- ✅ Environment configuration with Pydantic
- ✅ Health check endpoint
- ✅ Error handling and logging
- ✅ Production-ready code structure
- ✅ Automatic API documentation

### Database Schema & Relationships
- ✅ Company → Projects → Dashboards → Sessions hierarchy
- ✅ Role-based user management (Admin, Super User, Company User)
- ✅ JSON data storage for KPI dashboard sessions
- ✅ Foreign key relationships with cascade operations
- ✅ Automatic database initialization with default roles

### Role-Based Access Control
- ✅ **Admin**: Full access to all resources
- ✅ **Super User**: Elevated permissions for testing
- ✅ **Company User**: Limited to company-specific resources
- ✅ Permission decorators for route protection
- ✅ Company-level access validation

### Session Management
- ✅ JSON storage for KPI dashboard configurations
- ✅ Session versioning and naming
- ✅ Dashboard-specific session organization
- ✅ Rich data structure support for charts, filters, KPIs

### Default Data
- ✅ Auto-created roles (Admin, Super User, Company User)
- ✅ Default admin user (admin@example.com)
- ✅ Sample company and user for testing