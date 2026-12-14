
import requests

BASE_URL = "http://127.0.0.1:5000"

# ADMIN LOGIN
admin_session = requests.Session()

login = admin_session.post(
    f"{BASE_URL}/api/auth/login",
    json={
        "email": "nandini.test@gmail.com",
        "password": "Nandini@123"
    }
)

print("ADMIN LOGIN:", login.status_code)

# ASSIGN TICKET 8 TO EMPLOYEE 3
assign = admin_session.patch(
    f"{BASE_URL}/api/tickets/8",
    json={
        "assigned_to": 3
    }
)

print("ASSIGN TICKET:", assign.status_code)
print("ASSIGN RESPONSE:", assign.json())

# VERIFY AS ADMIN
tickets = admin_session.get(
    f"{BASE_URL}/api/tickets"
)

print("ADMIN TICKETS:", tickets.status_code)

# EMPLOYEE LOGIN
employee_session = requests.Session()

employee_login = employee_session.post(
    f"{BASE_URL}/api/auth/login",
    json={
        "email": "test_employee2@gmail.com",
        "password": "TestUser@456"
    }
)

print("EMPLOYEE LOGIN:", employee_login.status_code)

# EMPLOYEE VIEW ASSIGNED TICKET
employee_tickets = employee_session.get(
    f"{BASE_URL}/api/tickets"
)

print("EMPLOYEE TICKETS:", employee_tickets.status_code)
print(employee_tickets.json())
