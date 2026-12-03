import requests

url = "https://agify.io"
response = requests.get(url)
data = response.json()

name = data.get("name")
age = data.get("age")
birthday = data.get("birthday", "Not available")

print(f"Name: {name}")
print(f"Predicted age: {age}")
print(f"Birthday: {birthday}")

