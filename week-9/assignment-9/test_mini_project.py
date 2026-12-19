#====================================================================== 4 passed in 0.43s ======================================================================
import json
from mini_project import parse_countries

def load_sample():
    with open("sample_countries.json", encoding="utf-8") as file:
        return json.load(file)

def test_returns_13_places():
    data = load_sample()
    result = parse_countries(data)
    assert len(result) == 13

def test_first_country_germany():
    data = load_sample()
    result = parse_countries(data)
    first = result[0]
    assert first["name"] == "Germany"
    assert first["capital"] == "Berlin"
    assert first["region"] == "Europe"
    assert isinstance(first["population"], int)

def test_antarctica_empty_capitals_list():
    data = load_sample()
    result = parse_countries(data)
    antarctica = next(c for c in result if c["name"] == "Antarctica")
    assert antarctica["capital"] == "N/A"

def test_bouvet_island_missing_capitals_key():
    data = load_sample()
    result = parse_countries(data)
    bouvet = next(c for c in result if c["name"] == "Bouvet Island")
    assert bouvet["capital"] == "N/A"
