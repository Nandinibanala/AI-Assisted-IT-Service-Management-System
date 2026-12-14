
import requests

session = requests.Session()

base_url = "http://127.0.0.1:5000"

# 1. LOGIN
login_data = {
    "email": "nandini.test@gmail.com",
    "password": "Nandini@123"
}

login_response = session.post(
    f"{base_url}/api/auth/login",
    json=login_data
)

print("\nLOGIN:", login_response.status_code)
print(login_response.json())

# 2. EMPLOYEE DASHBOARD
employee_response = session.get(
    f"{base_url}/api/employee/dashboard"
)

print("\nEMPLOYEE DASHBOARD:", employee_response.status_code)
print(employee_response.json())

# 3. ADMIN DASHBOARD
admin_response = session.get(
    f"{base_url}/api/admin/dashboard"
)

print("\nADMIN DASHBOARD:", admin_response.status_code)
print(admin_response.json())
