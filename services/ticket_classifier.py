
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline


# Training data
training_data = [

    # Hardware
    "Laptop is not starting",
    "Computer screen is blank",
    "Keyboard is not working",
    "Monitor is damaged",
    "Mouse is not responding",
    "Printer is not working",
    "Laptop battery is draining quickly",
    "Charger is damaged",
    "Computer is overheating",
    "Hard disk is not detected",

    # Network
    "Internet is very slow",
    "WiFi connection is not working",
    "Network connection disconnected",
    "Unable to access internet",
    "Internet is not working",
    "Laptop is connected to WiFi but internet is not working",
    "Unable to connect to router",
    "Network is unavailable",
    "DNS server is not responding",
    "LAN connection problem",
    "IP address configuration problem",
    "WiFi keeps disconnecting",
    "No internet connection",
    "Network connectivity issue",

    # Software
    "Application is crashing",
    "Software is not opening",
    "Program shows an error",
    "Application is running slowly",
    "Unable to install software",
    "Software update failed",
    "Application is freezing",
    "Operating system error",
    "Program is not responding",
    "Application installation problem",

    # Access
    "Unable to login",
    "Password reset required",
    "Account is locked",
    "Access permission denied",
    "Unable to access my account",
    "Login credentials are incorrect",
    "User account is disabled",
    "Permission required to open file",
    "Authentication failed",
    "Password expired"
]


# Categories
categories = [

    # Hardware
    "Hardware", "Hardware", "Hardware", "Hardware",
    "Hardware", "Hardware", "Hardware", "Hardware",
    "Hardware", "Hardware",

    # Network
    "Network", "Network", "Network", "Network",
    "Network", "Network", "Network", "Network",
    "Network", "Network", "Network", "Network",
    "Network", "Network",

    # Software
    "Software", "Software", "Software", "Software",
    "Software", "Software", "Software", "Software",
    "Software", "Software",

    # Access
    "Access", "Access", "Access", "Access",
    "Access", "Access", "Access", "Access",
    "Access", "Access"
]


# Create AI model
model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", MultinomialNB(alpha=0.1))
])


# Train AI model
model.fit(training_data, categories)


# Predict ticket category
def classify_ticket(description):

    if not description or not description.strip():
        return "General"

    prediction = model.predict([description])

    return prediction[0]
