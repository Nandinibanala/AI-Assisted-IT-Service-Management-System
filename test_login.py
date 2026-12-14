import requests

url = "http://127.0.0.1:5000/api/auth/login"

data = {
    "email": "test_employee2@gmail.com",
    "password": "TestUser@456"
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())