"""Example script to demonstrate comprehensive API usage."""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_api():
    """Test all API endpoints with role-based access."""
    
    print("=== KPI Dashboard Backend API Test ===")
    
    # Test welcome message
    response = requests.get(f"{BASE_URL}/")
    print("\n1. Welcome:", response.json())
    
    # Test health check
    response = requests.get(f"{BASE_URL}/health")
    print("2. Health:", response.json())
    
    # Test roles
    print("\n=== Testing Roles ===")
    response = requests.get(f"{BASE_URL}/roles/")
    if response.status_code == 200:
        roles = response.json()
        print("Available roles:", [role['name'] for role in roles])
    else:
        print("Roles access denied (expected for non-admin users)")
    
    # Test users
    print("\n=== Testing Users ===")
    response = requests.get(f"{BASE_URL}/users/")
    if response.status_code == 200:
        users = response.json()
        print(f"Found {len(users)} users")
        for user in users:
            print(f"  - {user['name']} ({user['email']}) - Role: {user.get('role_name', 'N/A')}")
    
    # Test companies
    print("\n=== Testing Companies ===")
    
    # Create a company
    company_data = {
        "name": "Innovation Labs",
        "description": "A cutting-edge technology company"
    }
    response = requests.post(f"{BASE_URL}/companies/", json=company_data)
    if response.status_code == 200:
        company = response.json()
        print("Created company:", company['name'])
        company_id = company['id']
    else:
        print("Failed to create company:", response.status_code)
        return
    
    # Get all companies
    response = requests.get(f"{BASE_URL}/companies/")
    companies = response.json()
    print(f"Total companies: {len(companies)}")
    
    # Test projects
    print("\n=== Testing Projects ===")
    
    # Create a project
    project_data = {
        "company_id": company_id,
        "name": "KPI Analytics Platform",
        "description": "Advanced analytics and reporting platform",
        "type": "Analytics",
        "status": "active"
    }
    response = requests.post(f"{BASE_URL}/projects/", json=project_data)
    if response.status_code == 200:
        project = response.json()
        print("Created project:", project['name'])
        project_id = project['id']
    else:
        print("Failed to create project:", response.status_code)
        return
    
    # Get projects by company
    response = requests.get(f"{BASE_URL}/projects/?company_id={company_id}")
    projects = response.json()
    print(f"Projects for company {company_id}: {len(projects)}")
    
    # Test dashboards
    print("\n=== Testing Dashboards ===")
    
    # Create a dashboard
    dashboard_data = {
        "project_id": project_id,
        "title": "Executive KPI Dashboard",
        "description": "High-level KPIs for executive team"
    }
    response = requests.post(f"{BASE_URL}/dashboards/", json=dashboard_data)
    if response.status_code == 200:
        dashboard = response.json()
        print("Created dashboard:", dashboard['title'])
        dashboard_id = dashboard['id']
    else:
        print("Failed to create dashboard:", response.status_code)
        return
    
    # Get dashboards by project
    response = requests.get(f"{BASE_URL}/dashboards/?project_id={project_id}")
    dashboards = response.json()
    print(f"Dashboards for project {project_id}: {len(dashboards)}")
    
    # Test sessions
    print("\n=== Testing Sessions ===")
    
    # Create a session with sample KPI data
    session_data = {
        "dashboard_id": dashboard_id,
        "name": "Q4 2024 Review",
        "data": {
            "kpis": {
                "revenue": {"value": 1250000, "target": 1200000, "trend": "up"},
                "customer_satisfaction": {"value": 4.2, "target": 4.0, "trend": "up"},
                "conversion_rate": {"value": 3.8, "target": 4.0, "trend": "down"}
            },
            "filters": {
                "date_range": "2024-10-01 to 2024-12-31",
                "region": "North America"
            },
            "charts": [
                {"type": "line", "title": "Revenue Trend"},
                {"type": "bar", "title": "Regional Performance"}
            ]
        }
    }
    response = requests.post(f"{BASE_URL}/sessions/", json=session_data)
    if response.status_code == 200:
        session = response.json()
        print("Created session:", session['name'])
        print("Session data keys:", list(session['data'].keys()) if session['data'] else [])
    else:
        print("Failed to create session:", response.status_code)
    
    # Get sessions by dashboard
    response = requests.get(f"{BASE_URL}/sessions/?dashboard_id={dashboard_id}")
    sessions = response.json()
    print(f"Sessions for dashboard {dashboard_id}: {len(sessions)}")
    
    print("\n=== API Test Complete ===")
    print("\nNext steps:")
    print("- Visit http://localhost:8000/docs for interactive API documentation")
    print("- Test role-based access with different user types")
    print("- Implement frontend dashboard to visualize session data")

if __name__ == "__main__":
    test_api()