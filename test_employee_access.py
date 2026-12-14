
import requests

session = requests.Session()

BASE_URL = "http://127.0.0.1:5000"

# EMPLOYEE LOGIN
login = session.post(
    f"{BASE_URL}/api/auth/login",
    json={
        "email": "test_employee2@gmail.com",
        "password": "TestUser@456"
    }
)

print("EMPLOYEE LOGIN:", login.status_code)
print(login.json())

# CREATE OWN TICKET
ticket = session.post(
    f"{BASE_URL}/api/tickets",
    json={
        "title": "Employee Access Test",
        "description": "Testing employee ticket creation and access"
    }
)

print("CREATE TICKET:", ticket.status_code)
print("CREATE RESPONSE:", ticket.json())

# GET CREATED TICKET ID
ticket_data = ticket.json()
ticket_id = ticket_data.get("ticket_id")

if ticket_id is not None:

    # VIEW OWN TICKETS
    my_tickets = session.get(
        f"{BASE_URL}/api/tickets"
    )

    print("EMPLOYEE TICKETS:", my_tickets.status_code)
    print(my_tickets.json())

    # UPDATE OWN TICKET
    update = session.patch(
        f"{BASE_URL}/api/tickets/{ticket_id}",
        json={
            "status": "In Progress"
        }
    )

    print("EMPLOYEE UPDATE:", update.status_code)
    print(update.json())

    # VIEW OWN TICKET HISTORY
    history = session.get(
        f"{BASE_URL}/api/tickets/{ticket_id}/history"
    )

    print("EMPLOYEE HISTORY:", history.status_code)
    print(history.json())

else:
    print("Ticket ID not found. Check the CREATE RESPONSE.")
