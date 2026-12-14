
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

# ADMIN DASHBOARD
response = session.get(
    f"{BASE_URL}/api/admin/dashboard"
)

print("ANALYTICS:", response.status_code)

data = response.json()
print("DASHBOARD DATA:", data)

# VERIFY DASHBOARD STATISTICS
if response.status_code == 200:

    stats = data

    total = stats.get("total_tickets", 0)

    status_total = (
        stats.get("open_tickets", 0)
        + stats.get("in_progress_tickets", 0)
        + stats.get("resolved_tickets", 0)
        + stats.get("closed_tickets", 0)
    )

    print("TOTAL TICKETS:", total)
    print("STATUS TOTAL:", status_total)

    if total == status_total:
        print("ANALYTICS CHECK: PASSED")
    else:
        print("ANALYTICS CHECK: CHECK REQUIRED")

else:
    print("ANALYTICS CHECK: FAILED")
