
import requests
from datetime import datetime, timedelta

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

print("LOGIN:", login.status_code)

# CREATE CRITICAL TICKET
response = session.post(
    f"{BASE_URL}/api/tickets",
    json={
        "title": "Critical SLA Test",
        "description": "Testing critical priority SLA",
        "priority": "Critical"
    }
)

print("CREATE TICKET:", response.status_code)

data = response.json()
print("RESPONSE:", data)

# VERIFY SLA DEADLINE
if response.status_code == 201 and data.get("sla_deadline"):

    deadline = datetime.fromisoformat(data["sla_deadline"])
    now = datetime.utcnow()

    remaining = deadline - now

    print("SLA DEADLINE:", deadline)
    print("REMAINING HOURS:", round(remaining.total_seconds() / 3600, 2))

    if timedelta(hours=3, minutes=55) <= remaining <= timedelta(hours=4, minutes=5):
        print("SLA CHECK: PASSED - Critical ticket has approximately 4 hours SLA")
    else:
        print("SLA CHECK: CHECK REQUIRED")

else:
    print("SLA CHECK: FAILED - Deadline missing or ticket creation failed")
