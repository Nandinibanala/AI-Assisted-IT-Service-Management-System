
import requests

BASE_URL = "http://127.0.0.1:5000"

# EMPLOYEE LOGIN
session = requests.Session()

login = session.post(
    f"{BASE_URL}/api/auth/login",
    json={
        "email": "test_employee2@gmail.com",
        "password": "TestUser@456"
    }
)

print("EMPLOYEE LOGIN:", login.status_code)

# UPDATE TICKET 8 ASSIGNED BY ADMIN
update = session.patch(
    f"{BASE_URL}/api/tickets/8",
    json={
        "status": "In Progress"
    }
)

print("ASSIGNED TICKET UPDATE:", update.status_code)
print("UPDATE RESPONSE:", update.json())

# VIEW TICKET HISTORY
history = session.get(
    f"{BASE_URL}/api/tickets/8/history"
)

print("TICKET HISTORY:", history.status_code)
print("HISTORY DATA:", history.json())

