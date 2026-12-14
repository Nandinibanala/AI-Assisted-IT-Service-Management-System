
import requests

session = requests.Session()

BASE_URL = "http://127.0.0.1:5000"

# Admin login
login = session.post(
    f"{BASE_URL}/api/auth/login",
    json={
        "email": "nandini.test@gmail.com",
        "password": "Nandini@123"
    }
)

print("LOGIN:", login.status_code)

# Update ticket 4
update = session.patch(
    f"{BASE_URL}/api/tickets/4",
    json={
        "priority": "High",
        "status": "In Progress"
    }
)

print("UPDATE:", update.status_code)
print("UPDATE RESPONSE:", update.json())

# View ticket history
history = session.get(
    f"{BASE_URL}/api/tickets/4/history"
)

print("HISTORY:", history.status_code)
print("HISTORY DATA:", history.json())

