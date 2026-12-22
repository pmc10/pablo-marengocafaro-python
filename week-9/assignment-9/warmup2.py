import requests

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
response = requests.get(url)
data = response.json()

print(f"Name: {data['name']}")
print(f"Age: {data['age']}")
print(f"Birthday: {data.get('birthday', 'Not available')}")

