
import requests

session = requests.Session()

base_url = "http://127.0.0.1:5000"

# LOGIN
login_data = {
    "email": "nandini.test@gmail.com",
    "password": "Nandini@123"
}

login = session.post(
    f"{base_url}/api/auth/login",
    json=login_data
)

print("LOGIN:", login.status_code, login.json())

# CREATE TICKET
ticket_data = {
    "title": "Laptop Not Working",
    "description": "My laptop is not starting properly.",
    "priority": "High"
}

create = session.post(
    f"{base_url}/api/tickets",
    json=ticket_data
)

print("\nCREATE TICKET:", create.status_code, create.json())

# VIEW TICKETS
view = session.get(f"{base_url}/api/tickets")

print("\nVIEW TICKETS:", view.status_code, view.json())
