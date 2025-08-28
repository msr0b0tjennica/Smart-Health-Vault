import requests

# URL of your FastAPI endpoint
url = "http://127.0.0.1:5000/users"

# Send GET request without params
response = requests.get(url)

if response.status_code == 200:
    print(response.json())   # 👉 {'message': 'Hello from FastAPI!'}
else:
    print("Error:", response.status_code)