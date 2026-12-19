import os
import requests

api_key = os.environ.get("REST_COUNTRIES_API_KEY")
url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
headers = {"Authorization": f"Bearer {api_key}"}

response = requests.get(url, headers=headers)
data = response.json()
countries = data["data"]["objects"]

for item in countries[:10]:
    print(item["names"]["common"])
