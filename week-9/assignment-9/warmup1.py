import requests

url = "https://agify.io"
response = requests.get(url)

print(f"Status code: {response.status_code}")
print(f"Response: {response.json()}")
