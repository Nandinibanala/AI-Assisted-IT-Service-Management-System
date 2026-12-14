
import requests

session = requests.Session()

base_url = "http://127.0.0.1:5000/api/auth"

# 1. LOGIN
login_data = {
    "email": "nandini.test@gmail.com",
    "password": "Nandini@123"
}

login_response = session.post(
    f"{base_url}/login",
    json=login_data
)

print("\nLOGIN:")
print("Status:", login_response.status_code)
print("Response:", login_response.json())


# 2. CHECK SESSION
me_response = session.get(f"{base_url}/me")

print("\nCHECK SESSION:")
print("Status:", me_response.status_code)
print("Response:", me_response.json())


# 3. LOGOUT
logout_response = session.post(f"{base_url}/logout")

print("\nLOGOUT:")
print("Status:", logout_response.status_code)
print("Response:", logout_response.json())


# 4. CHECK SESSION AFTER LOGOUT
final_response = session.get(f"{base_url}/me")

print("\nAFTER LOGOUT:")
print("Status:", final_response.status_code)
print("Response:", final_response.json())
