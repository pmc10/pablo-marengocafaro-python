import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

url = "https://restcountries.com"
headers = {"Authorization": f"Bearer {API_KEY}"}

response = requests.get(url, headers=headers)
data = response.json()

countries = data.get("data", {}).get("objects", [])

for country in countries[:10]:
    common_name = country.get("names", {}).get("common", "Unknown")
    print(common_name)
