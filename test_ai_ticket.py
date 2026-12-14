import requests

session = requests.Session()

base_url = "http://127.0.0.1:5000"

# ADMIN LOGIN
login = session.post(
    f"{base_url}/api/auth/login",
    json={
        "email": "nandini.test@gmail.com",
        "password": "Nandini@123"
    }
)

print("LOGIN:", login.status_code)

# CREATE TICKET
ticket = session.post(
    f"{base_url}/api/tickets",
    json={
        "title": "Internet Problem",
        "description": "My WiFi connection is not working",
        "priority": "High"
    }
)

print("CREATE TICKET:", ticket.status_code)
print(ticket.json())