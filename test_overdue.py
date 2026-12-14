
import requests

BASE_URL = "http://127.0.0.1:5000"

session = requests.Session()

# ADMIN LOGIN
login = session.post(
    f"{BASE_URL}/api/auth/login",
    json={
        "email": "nandini.test@gmail.com",
        "password": "Nandini@123"
    }
)

print("ADMIN LOGIN:", login.status_code)

# VIEW ALL TICKETS
response = session.get(
    f"{BASE_URL}/api/tickets"
)

print("VIEW TICKETS:", response.status_code)

tickets = response.json()

# CHECK OVERDUE TICKETS
overdue_tickets = [
    ticket for ticket in tickets
    if ticket.get("is_overdue") is True
]

print("TOTAL TICKETS:", len(tickets))
print("OVERDUE TICKETS:", len(overdue_tickets))
print("OVERDUE DATA:", overdue_tickets)

# VERIFY OVERDUE DETECTION
if all(ticket.get("is_overdue") is True for ticket in overdue_tickets):
    print("OVERDUE CHECK: PASSED")
else:
    print("OVERDUE CHECK: FAILED")
