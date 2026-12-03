import os
import requests


def fetch_countries():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        exit()

    url = "https://restcountries.com"
    headers = {"Authorization": f"Bearer {api_key}"}

    try:
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            print(f"Error: API request failed with status code {response.status_code}.")
            exit()
        raw_data = response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: Could not reach the server ({e}).")
        exit()

    raw_countries = raw_data.get("data", {}).get("objects", [])
    clean_countries = []

    for item in raw_countries:
        names = item.get("names", {})
        name = names.get("common") or names.get("official") or "Unknown"

        capitals = item.get("capitals", [])
        if capitals and isinstance(capitals, list):
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        region = item.get("region") or "N/A"
        population = item.get("population", 0)

        clean_countries.append({
            "name": name,
            "capital": capital,
            "region": region,
            "population": population,
        })

    return clean_countries


def print_country(country):
    print(
        f"{country['name']} - Capital: {country['capital']} | "
        f"Region: {country['region']} | Population: {country['population']:,}"
    )


def search_by_name(countries):
    term = input("Search: ").strip().lower()
    matches = [c for c in countries if term in c["name"].lower()]

    if not matches:
        print("No matching countries found.")
        return

    for country in matches:
        print_country(country)


def filter_by_region(countries):
    region_query = input("Enter region (e.g., Africa, Asia, Europe): ").strip().lower()
    matches = [c for c in countries if c["region"].lower() == region_query]

    if not matches:
        print("No countries found for that region.")
        return

    sorted_matches = sorted(matches, key=lambda c: c["population"], reverse=True)

    for country in sorted_matches:
        print_country(country)


def main():
    countries = fetch_countries()

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
