# Admin CRUD API - cURL Examples

## Authentication
All admin API requests require Admin role:
```bash
-H "X-Role: Admin" -H "X-User-ID: 1"
```

## Companies

### Create Company
```bash
curl -X POST http://localhost:8000/admin/companies/ \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "name": "Tech Innovations Corp",
    "description": "Leading technology company"
  }'
```

### List All Companies
```bash
curl http://localhost:8000/admin/companies/ \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

## Projects

### Create Project Under Company
```bash
curl -X POST http://localhost:8000/admin/projects/1 \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "name": "Analytics Platform",
    "description": "Advanced analytics and reporting",
    "type": "Analytics",
    "status": "active"
  }'
```

### List Projects for Company
```bash
curl http://localhost:8000/admin/projects/1 \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

## Dashboards

### Create Dashboard Under Project
```bash
curl -X POST http://localhost:8000/admin/dashboards/1 \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "title": "Executive KPI Dashboard",
    "description": "High-level KPIs for executives"
  }'
```

### List Dashboards for Project
```bash
curl http://localhost:8000/admin/dashboards/1 \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

## Sessions

### Create Session Under Dashboard
```bash
curl -X POST http://localhost:8000/admin/sessions/1 \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{
    "name": "Q4 2024 Performance Review",
    "data": {
      "kpis": {
        "revenue": {"value": 2500000, "target": 2000000, "trend": "up"},
        "customers": {"value": 1500, "target": 1200, "trend": "up"}
      },
      "metadata": {
        "session_type": "quarterly",
        "created_by": "admin"
      }
    }
  }'
```

### List Sessions for Dashboard
```bash
curl http://localhost:8000/admin/sessions/1 \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1"
```

## Role-Based Access Testing

### Non-Admin Access (Should Fail with 403)
```bash
curl -X POST http://localhost:8000/admin/companies/ \
  -H "Content-Type: application/json" \
  -H "X-Role: Company User" \
  -H "X-User-ID: 2" \
  -d '{
    "name": "Unauthorized Company",
    "description": "This should fail"
  }'
```

## Complete Workflow Example
```bash
# 1. Create Company
COMPANY_ID=$(curl -s -X POST http://localhost:8000/admin/companies/ \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{"name": "Test Corp", "description": "Test company"}' | jq -r '.id')

# 2. Create Project
PROJECT_ID=$(curl -s -X POST http://localhost:8000/admin/projects/$COMPANY_ID \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{"name": "Test Project", "type": "Analytics"}' | jq -r '.id')

# 3. Create Dashboard
DASHBOARD_ID=$(curl -s -X POST http://localhost:8000/admin/dashboards/$PROJECT_ID \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{"title": "Test Dashboard"}' | jq -r '.id')

# 4. Create Session
curl -X POST http://localhost:8000/admin/sessions/$DASHBOARD_ID \
  -H "Content-Type: application/json" \
  -H "X-Role: Admin" \
  -H "X-User-ID: 1" \
  -d '{"name": "Test Session", "data": {"test": "data"}}'

echo "Created complete hierarchy: Company $COMPANY_ID -> Project $PROJECT_ID -> Dashboard $DASHBOARD_ID"
```