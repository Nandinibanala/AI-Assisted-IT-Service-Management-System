import requests

url = "http://127.0.0.1:5000/api/auth/register"

data = {
    "username": "employee1",
    "email": "employee1@gmail.com",
    "password": "Nandini@456"
}

response = requests.post(url, json=data)

print("STATUS:", response.status_code)
print("RESPONSE:", response.json())