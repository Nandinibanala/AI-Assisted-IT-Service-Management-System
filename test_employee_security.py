
import requests

session = requests.Session()

BASE_URL = "http://127.0.0.1:5000"

# LOGIN AS EMPLOYEE 2
login = session.post(
    f"{BASE_URL}/api/auth/login",
    json={
        "email": "test_employee2@gmail.com",
        "password": "TestUser@456"
    }
)

print("EMPLOYEE LOGIN:", login.status_code)

# TRY TO UPDATE ANOTHER EMPLOYEE'S TICKET
update = session.patch(
    f"{BASE_URL}/api/tickets/1",
    json={
        "status": "Resolved"
    }
)

print("OTHER EMPLOYEE TICKET UPDATE:", update.status_code)
print("UPDATE RESPONSE:", update.json())

# TRY TO VIEW ANOTHER EMPLOYEE'S TICKET HISTORY
history = session.get(
    f"{BASE_URL}/api/tickets/1/history"
)

print("OTHER EMPLOYEE TICKET HISTORY:", history.status_code)
print("HISTORY RESPONSE:", history.json())
