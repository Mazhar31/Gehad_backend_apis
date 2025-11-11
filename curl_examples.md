# API Testing with cURL Examples

## Authentication Headers
All API requests require these headers for mock authentication:
- `X-Role`: Admin, Super User, or Company User
- `X-User-ID`: Numeric user ID
- `X-Company-ID`: Numeric company ID (optional, for Company Users)

## Health Check
```bash
curl http://localhost:8000/health
```

## Companies

### Create Company
```bash
curl -X POST http://localhost:8000/api/v1/companies/ \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "name": "Tech Innovations Inc",
    "description": "Leading technology company"
  }'
```

### Get All Companies
```bash
curl http://localhost:8000/api/v1/companies/ \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

### Get Company by ID
```bash
curl http://localhost:8000/api/v1/companies/1 \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

## Projects

### Create Project
```bash
curl -X POST http://localhost:8000/api/v1/projects/ \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "company_id": 1,
    "name": "Analytics Platform",
    "description": "Advanced analytics and reporting",
    "type": "Analytics",
    "status": "active"
  }'
```

### Get Projects with Filter
```bash
curl "http://localhost:8000/api/v1/projects/?company_id=1&status=active" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

## Dashboards

### Create Dashboard
```bash
curl -X POST http://localhost:8000/api/v1/dashboards/ \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "project_id": 1,
    "title": "Executive KPI Dashboard",
    "description": "High-level KPIs for executives"
  }'
```

### Get Dashboards by Project
```bash
curl "http://localhost:8000/api/v1/dashboards/?project_id=1" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

## Sessions

### Create Session with KPI Data
```bash
curl -X POST http://localhost:8000/api/v1/sessions/ \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "dashboard_id": 1,
    "name": "Q4 2024 Performance",
    "data": {
      "kpis": {
        "revenue": {"value": 2500000, "target": 2000000, "trend": "up"},
        "customers": {"value": 1500, "target": 1200, "trend": "up"},
        "satisfaction": {"value": 4.5, "target": 4.0, "trend": "stable"}
      },
      "filters": {
        "date_range": "2024-10-01 to 2024-12-31",
        "region": "North America"
      },
      "charts": [
        {"type": "line", "title": "Revenue Trend"},
        {"type": "bar", "title": "Customer Growth"}
      ]
    }
  }'
```

### Get Sessions by Dashboard
```bash
curl "http://localhost:8000/api/v1/sessions/?dashboard_id=1" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

## Users

### Create User
```bash
curl -X POST http://localhost:8000/api/v1/users/ \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "email": "john.doe@techcorp.com",
    "name": "John Doe",
    "role_id": 3,
    "company_id": 1
  }'
```

### Get Current User Profile
```bash
curl http://localhost:8000/api/v1/users/me/profile \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

## Roles

### Get All Roles
```bash
curl http://localhost:8000/api/v1/roles/ \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

## Role-Based Access Testing

### As Company User (Limited Access)
```bash
# Company User can only access their company's resources
curl http://localhost:8000/api/v1/companies/1 \
  -H "X-Role: Company User" \
  -H "X-User-ID: 3" \
  -H "X-Company-ID: 1"

# This should fail (403 Forbidden)
curl http://localhost:8000/api/v1/companies/2 \
  -H "X-Role: Company User" \
  -H "X-User-ID: 3" \
  -H "X-Company-ID: 1"
```

### As Super User (Elevated Permissions)
```bash
curl http://localhost:8000/api/v1/companies/ \
  -H "X-Role: Super User" \
  -H "X-User-ID: 2"
```

## Update Operations

### Update Company
```bash
curl -X PUT http://localhost:8000/api/v1/companies/1 \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "name": "Tech Innovations Corp (Updated)",
    "description": "Updated description"
  }'
```

### Update Session Data
```bash
curl -X PUT http://localhost:8000/api/v1/sessions/1 \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "name": "Q4 2024 Performance (Updated)",
    "data": {
      "kpis": {
        "revenue": {"value": 2750000, "target": 2000000, "trend": "up"},
        "customers": {"value": 1650, "target": 1200, "trend": "up"}
      }
    }
  }'
```

## Delete Operations

### Delete Session
```bash
curl -X DELETE http://localhost:8000/api/v1/sessions/1 \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

### Delete Dashboard
```bash
curl -X DELETE http://localhost:8000/api/v1/dashboards/1 \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```