import requests

response = requests.post(
    "http://localhost:8000/predict",
    json={"symptoms": ["fever", "cough"]}
)
print(response.json())
