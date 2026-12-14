from services.ticket_classifier import classify_ticket

test_cases = [
    "My laptop is not turning on",
    "WiFi is disconnected",
    "Application keeps crashing",
    "I forgot my password"
]

for description in test_cases:

    category = classify_ticket(description)

    print("Ticket:", description)
    print("Predicted Category:", category)
    print("--------------------------")