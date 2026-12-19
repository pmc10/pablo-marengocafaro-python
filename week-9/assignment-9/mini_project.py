import os
import sys
import requests

BASE_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population&limit=100"

def fetch_all_countries(api_key):
    headers = {"Authorization": f"Bearer {api_key}"}
    all_objects = []
    offset = 0
    more = True

    while more:
        url = f"{BASE_URL}&offset={offset}"
        try:
            response = requests.get(url, headers=headers, timeout=10)
        except requests.exceptions.RequestException as e:
            print(f"Network error: Could not reach the server. ({e})")
            sys.exit(1)

        if response.status_code != 200:
            print(f"API error: Received status code {response.status_code}.")
            sys.exit(1)

        payload = response.json()
        all_objects.extend(payload["data"]["objects"])
        more = payload["data"]["meta"]["more"]
        offset += 100

    return {"data": {"objects": all_objects}}

def parse_countries(data):
    countries = []
    for country in data["data"]["objects"]:
        capitals = country.get("capitals")
        capital_name = capitals[0]["name"] if capitals else "N/A"

        countries.append({
            "name": country["names"]["common"],
            "capital": capital_name,
            "region": country["region"],
            "population": country["population"],
        })
    return countries

def print_country(country):
    print(
        f"{country['name']} - Capital: {country['capital']} | "
        f"Region: {country['region']} | Population: {country['population']:,}"
    )

def main():
    api_key = os.environ.get("REST_COUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set REST_COUNTRIES_API_KEY and try again.")
        sys.exit(1)

    print("Fetching countries data...")
    raw_data = fetch_all_countries(api_key)
    countries = parse_countries(raw_data)

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            term = input("Search: ").strip().lower()
            matches = [c for c in countries if term in c["name"].lower()]
            if not matches:
                print("No countries found matching that name.")
            else:
                for c in matches:
                    print_country(c)

        elif choice == "2":
            region = input("Region (e.g., Africa, Asia, Europe): ").strip().lower()
            matches = [c for c in countries if c["region"].lower() == region]
            if not matches:
                print("No countries found in that region.")
            else:
                matches.sort(key=lambda c: c["population"], reverse=True)
                for c in matches:
                    print_country(c)

        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
