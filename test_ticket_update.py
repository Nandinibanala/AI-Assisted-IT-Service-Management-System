
import requests

session = requests.Session()
base_url = "http://127.0.0.1:5000"

# LOGIN
login = session.post(
    f"{base_url}/api/auth/login",
    json={
        "email": "nandini.test@gmail.com",
        "password": "Nandini@123"
    }
)

print("LOGIN:", login.status_code)

# UPDATE TICKET
update = session.patch(
    f"{base_url}/api/tickets/1",
    json={
        "priority": "Critical",
        "status": "In Progress"
    }
)

print("UPDATE:", update.status_code, update.json())

# VIEW UPDATED TICKETS
view = session.get(f"{base_url}/api/tickets")

print("TICKETS:", view.status_code, view.json())
