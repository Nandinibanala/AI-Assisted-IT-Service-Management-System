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

print("ADMIN LOGIN:", login.status_code, login.json())

# ADMIN DASHBOARD
dashboard = session.get(
    f"{base_url}/api/admin/dashboard"
)

print("\nADMIN DASHBOARD:", dashboard.status_code)
print(dashboard.json())

# VIEW ALL TICKETS
tickets = session.get(
    f"{base_url}/api/tickets"
)

print("\nALL TICKETS:", tickets.status_code)
print(tickets.json())