"""Comprehensive API testing script with role-based access examples."""

import requests
import json

BASE_URL = "http://localhost:8000/api/v1"

def test_with_role(role="Admin", user_id=1, company_id=None):
    """Test API endpoints with specific role headers."""
    headers = {
        "X-Role": role,
        "X-User-ID": str(user_id),
        "Content-Type": "application/json"
    }
    if company_id:
        headers["X-Company-ID"] = str(company_id)
    
    print(f"\n=== Testing as {role} (User ID: {user_id}) ===")
    
    # Test Companies
    print("\n--- Companies ---")
    
    # Create company
    company_data = {
        "name": f"Test Corp ({role})",
        "description": f"Test company created by {role}"
    }
    response = requests.post(f"{BASE_URL}/companies/", json=company_data, headers=headers)
    if response.status_code == 201:
        company = response.json()
        print(f"✓ Created company: {company['name']} (ID: {company['id']})")
        company_id = company['id']
    else:
        print(f"✗ Failed to create company: {response.status_code} - {response.text}")
        return
    
    # Get companies
    response = requests.get(f"{BASE_URL}/companies/", headers=headers)
    if response.status_code == 200:
        companies = response.json()
        print(f"✓ Retrieved {len(companies)} companies")
    else:
        print(f"✗ Failed to get companies: {response.status_code}")
    
    # Test Projects
    print("\n--- Projects ---")
    
    # Create project
    project_data = {
        "company_id": company_id,
        "name": f"Analytics Project ({role})",
        "description": "Test analytics project",
        "type": "Analytics",
        "status": "active"
    }
    response = requests.post(f"{BASE_URL}/projects/", json=project_data, headers=headers)
    if response.status_code == 201:
        project = response.json()
        print(f"✓ Created project: {project['name']} (ID: {project['id']})")
        project_id = project['id']
    else:
        print(f"✗ Failed to create project: {response.status_code} - {response.text}")
        return
    
    # Get projects with filter
    response = requests.get(f"{BASE_URL}/projects/?company_id={company_id}", headers=headers)
    if response.status_code == 200:
        projects = response.json()
        print(f"✓ Retrieved {len(projects)} projects for company {company_id}")
    else:
        print(f"✗ Failed to get projects: {response.status_code}")
    
    # Test Dashboards
    print("\n--- Dashboards ---")
    
    # Create dashboard
    dashboard_data = {
        "project_id": project_id,
        "title": f"KPI Dashboard ({role})",
        "description": "Test KPI dashboard"
    }
    response = requests.post(f"{BASE_URL}/dashboards/", json=dashboard_data, headers=headers)
    if response.status_code == 201:
        dashboard = response.json()
        print(f"✓ Created dashboard: {dashboard['title']} (ID: {dashboard['id']})")
        dashboard_id = dashboard['id']
    else:
        print(f"✗ Failed to create dashboard: {response.status_code} - {response.text}")
        return
    
    # Test Sessions
    print("\n--- Sessions ---")
    
    # Create session with KPI data
    session_data = {
        "dashboard_id": dashboard_id,
        "name": f"Q4 2024 Session ({role})",
        "data": {
            "kpis": {
                "revenue": {"value": 1500000, "target": 1400000, "trend": "up"},
                "customers": {"value": 2500, "target": 2000, "trend": "up"},
                "satisfaction": {"value": 4.3, "target": 4.0, "trend": "stable"}
            },
            "filters": {
                "date_range": "2024-10-01 to 2024-12-31",
                "region": "Global"
            },
            "charts": [
                {"type": "line", "title": "Revenue Trend", "data": []},
                {"type": "bar", "title": "Customer Growth", "data": []}
            ]
        }
    }
    response = requests.post(f"{BASE_URL}/sessions/", json=session_data, headers=headers)
    if response.status_code == 201:
        session = response.json()
        print(f"✓ Created session: {session['name']} (ID: {session['id']})")
        print(f"  Session KPIs: {list(session['data']['kpis'].keys()) if session['data'] else 'None'}")
    else:
        print(f"✗ Failed to create session: {response.status_code} - {response.text}")
    
    # Get sessions for dashboard
    response = requests.get(f"{BASE_URL}/sessions/?dashboard_id={dashboard_id}", headers=headers)
    if response.status_code == 200:
        sessions = response.json()
        print(f"✓ Retrieved {len(sessions)} sessions for dashboard {dashboard_id}")
    else:
        print(f"✗ Failed to get sessions: {response.status_code}")
    
    # Test Users (Admin only)
    if role == "Admin":
        print("\n--- Users ---")
        
        # Create user
        user_data = {
            "email": f"testuser_{user_id}@example.com",
            "name": f"Test User {user_id}",
            "role_id": 3,  # Company User role
            "company_id": company_id
        }
        response = requests.post(f"{BASE_URL}/users/", json=user_data, headers=headers)
        if response.status_code == 201:
            user = response.json()
            print(f"✓ Created user: {user['name']} ({user['email']})")
        else:
            print(f"✗ Failed to create user: {response.status_code} - {response.text}")
        
        # Get users
        response = requests.get(f"{BASE_URL}/users/", headers=headers)
        if response.status_code == 200:
            users = response.json()
            print(f"✓ Retrieved {len(users)} users")
        else:
            print(f"✗ Failed to get users: {response.status_code}")
    
    # Test Roles (Admin only)
    if role == "Admin":
        print("\n--- Roles ---")
        
        response = requests.get(f"{BASE_URL}/roles/", headers=headers)
        if response.status_code == 200:
            roles = response.json()
            print(f"✓ Retrieved {len(roles)} roles:")
            for role_obj in roles:
                print(f"  - {role_obj['name']} (ID: {role_obj['id']})")
        else:
            print(f"✗ Failed to get roles: {response.status_code}")
    
    return company_id


def test_access_control():
    """Test role-based access control."""
    print("\n" + "="*60)
    print("ROLE-BASED ACCESS CONTROL TESTING")
    print("="*60)
    
    # Test as Admin (full access)
    admin_company_id = test_with_role("Admin", user_id=1)
    
    # Test as Super User (elevated permissions)
    test_with_role("Super User", user_id=2)
    
    # Test as Company User (limited access)
    if admin_company_id:
        test_with_role("Company User", user_id=3, company_id=admin_company_id)
    
    # Test access violations
    print("\n--- Testing Access Violations ---")
    
    # Company User trying to access different company
    headers = {
        "X-Role": "Company User",
        "X-User-ID": "4",
        "X-Company-ID": "999",  # Non-existent company
        "Content-Type": "application/json"
    }
    
    response = requests.get(f"{BASE_URL}/companies/1", headers=headers)
    if response.status_code == 403:
        print("✓ Company User correctly denied access to other company")
    else:
        print(f"✗ Access control failed: {response.status_code}")


def main():
    """Main testing function."""
    print("KPI Dashboard Backend - Comprehensive API Testing")
    print("="*60)
    
    # Test basic connectivity
    try:
        response = requests.get("http://localhost:8000/health")
        if response.status_code == 200:
            print("✓ Backend is running and healthy")
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to backend. Make sure it's running on localhost:8000")
        return
    
    # Test role-based access
    test_access_control()
    
    print("\n" + "="*60)
    print("API TESTING COMPLETE")
    print("="*60)
    print("\nNext steps:")
    print("- Visit http://localhost:8000/docs for interactive API documentation")
    print("- Test different role combinations using X-Role, X-User-ID, X-Company-ID headers")
    print("- Implement frontend dashboard to visualize session data")


if __name__ == "__main__":
    main()