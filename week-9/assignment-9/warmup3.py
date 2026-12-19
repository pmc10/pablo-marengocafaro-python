import requests

url = "https://thisurldoesnotexist.example.com)"

try:
    response = requests.get(url, timeout=5)
    if response.status_code == 200:
        print(response.json())
    else:
        print(f"Error: Server returned status code {response.status_code}")
except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")

