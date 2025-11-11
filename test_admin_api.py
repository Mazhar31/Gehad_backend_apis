"""Test script for Admin CRUD APIs."""

import requests
import json

BASE_URL = "http://localhost:8000/admin"

def test_admin_apis():
    """Test all admin CRUD APIs with proper role-based access."""
    
    # Admin headers
    admin_headers = {
        "X-Role": "Admin",
        "X-User-ID": "1",
        "Content-Type": "application/json"
    }
    
    # Non-admin headers (should get 403)
    user_headers = {
        "X-Role": "Company User",
        "X-User-ID": "2",
        "X-Company-ID": "1",
        "Content-Type": "application/json"
    }
    
    print("=== Testing Admin CRUD APIs ===\n")
    
    # Test 1: Create Company (Admin)
    print("1. Creating company as Admin...")
    company_data = {
        "name": "Admin Test Corp",
        "description": "Company created via admin API"
    }
    response = requests.post(f"{BASE_URL}/companies/", json=company_data, headers=admin_headers)
    if response.status_code == 201:
        company = response.json()
        company_id = company['id']
        print(f"✓ Company created: {company['name']} (ID: {company_id})")
    else:
        print(f"✗ Failed to create company: {response.status_code} - {response.text}")
        return
    
    # Test 2: List Companies (Admin)
    print("\n2. Listing companies as Admin...")
    response = requests.get(f"{BASE_URL}/companies/", headers=admin_headers)
    if response.status_code == 200:
        companies = response.json()
        print(f"✓ Retrieved {len(companies)} companies")
    else:
        print(f"✗ Failed to list companies: {response.status_code}")
    
    # Test 3: Create Project (Admin)
    print(f"\n3. Creating project under company {company_id} as Admin...")
    project_data = {
        "name": "Admin Analytics Project",
        "description": "Project created via admin API",
        "type": "Analytics",
        "status": "active"
    }
    response = requests.post(f"{BASE_URL}/projects/{company_id}", json=project_data, headers=admin_headers)
    if response.status_code == 201:
        project = response.json()
        project_id = project['id']
        print(f"✓ Project created: {project['name']} (ID: {project_id})")
    else:
        print(f"✗ Failed to create project: {response.status_code} - {response.text}")
        return
    
    # Test 4: List Projects (Admin)
    print(f"\n4. Listing projects for company {company_id} as Admin...")
    response = requests.get(f"{BASE_URL}/projects/{company_id}", headers=admin_headers)
    if response.status_code == 200:
        projects = response.json()
        print(f"✓ Retrieved {len(projects)} projects for company {company_id}")
    else:
        print(f"✗ Failed to list projects: {response.status_code}")
    
    # Test 5: Create Dashboard (Admin)
    print(f"\n5. Creating dashboard under project {project_id} as Admin...")
    dashboard_data = {
        "title": "Admin KPI Dashboard",
        "description": "Dashboard created via admin API"
    }
    response = requests.post(f"{BASE_URL}/dashboards/{project_id}", json=dashboard_data, headers=admin_headers)
    if response.status_code == 201:
        dashboard = response.json()
        dashboard_id = dashboard['id']
        print(f"✓ Dashboard created: {dashboard['title']} (ID: {dashboard_id})")
    else:
        print(f"✗ Failed to create dashboard: {response.status_code} - {response.text}")
        return
    
    # Test 6: List Dashboards (Admin)
    print(f"\n6. Listing dashboards for project {project_id} as Admin...")
    response = requests.get(f"{BASE_URL}/dashboards/{project_id}", headers=admin_headers)
    if response.status_code == 200:
        dashboards = response.json()
        print(f"✓ Retrieved {len(dashboards)} dashboards for project {project_id}")
    else:
        print(f"✗ Failed to list dashboards: {response.status_code}")
    
    # Test 7: Create Session (Admin)
    print(f"\n7. Creating session under dashboard {dashboard_id} as Admin...")
    session_data = {
        "name": "Admin Test Session",
        "data": {
            "kpis": {
                "revenue": {"value": 5000000, "target": 4500000, "trend": "up"},
                "efficiency": {"value": 85, "target": 80, "trend": "up"}
            },
            "metadata": {
                "created_by": "admin",
                "session_type": "quarterly_review"
            }
        }
    }
    response = requests.post(f"{BASE_URL}/sessions/{dashboard_id}", json=session_data, headers=admin_headers)
    if response.status_code == 201:
        session = response.json()
        session_id = session['id']
        print(f"✓ Session created: {session['name']} (ID: {session_id})")
        print(f"  Session data keys: {list(session['data'].keys()) if session['data'] else 'None'}")
    else:
        print(f"✗ Failed to create session: {response.status_code} - {response.text}")
        return
    
    # Test 8: List Sessions (Admin)
    print(f"\n8. Listing sessions for dashboard {dashboard_id} as Admin...")
    response = requests.get(f"{BASE_URL}/sessions/{dashboard_id}", headers=admin_headers)
    if response.status_code == 200:
        sessions = response.json()
        print(f"✓ Retrieved {len(sessions)} sessions for dashboard {dashboard_id}")
    else:
        print(f"✗ Failed to list sessions: {response.status_code}")
    
    # Test 9: Role-based Access Control (Non-Admin should get 403)
    print("\n9. Testing role-based access control...")
    print("   Attempting to create company as Company User (should fail)...")
    response = requests.post(f"{BASE_URL}/companies/", json=company_data, headers=user_headers)
    if response.status_code == 403:
        print("✓ Company User correctly denied access (403 Forbidden)")
    else:
        print(f"✗ Access control failed: {response.status_code}")
    
    print("\n=== Admin API Testing Complete ===")
    print(f"\nCreated hierarchy:")
    print(f"Company: {company['name']} (ID: {company_id})")
    print(f"└── Project: {project['name']} (ID: {project_id})")
    print(f"    └── Dashboard: {dashboard['title']} (ID: {dashboard_id})")
    print(f"        └── Session: {session['name']} (ID: {session_id})")


def main():
    """Main test function."""
    print("Admin CRUD API Testing")
    print("=" * 50)
    
    # Test connectivity
    try:
        response = requests.get("http://localhost:8000/health")
        if response.status_code == 200:
            print("✓ Backend is running and healthy\n")
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to backend. Make sure it's running on localhost:8000")
        return
    
    # Run admin API tests
    test_admin_apis()
    
    print("\n" + "=" * 50)
    print("Testing complete!")
    print("Visit http://localhost:8000/docs to see all API endpoints")


if __name__ == "__main__":
    main()