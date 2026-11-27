"""Resy scraper API: DataGuru Python SDK example.

Runs DataGuru's Resy APIs and prints the JSON they return:
  - Resy Restaurant Details: $0.0022 per successful request ($2.20 per 1,000)
  - Resy Restaurant Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py resy-restaurant-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def resy_restaurant_details(dg):
    """Resy Restaurant Details: Get a Resy restaurant from its URL, including cuisine, price band, rating, descriptions and booking notes, address and coordinates, phone, website, social links, party sizes, guides it features in, photos and the open reservation times for a date and party size."""
    return dg.call(
        "resy-restaurant-details",
        restaurant_url="https://resy.com/cities/new-york-ny/venues/crazy-pizza",
    )


def resy_restaurant_search(dg):
    """Resy Restaurant Search: Search Resy restaurants in a city, optionally by cuisine, name or keyword, and get matching restaurants with cuisine, price band, ratings, neighborhood, coordinates, phone, photos and the open reservation times for a date and party size."""
    return dg.call(
        "resy-restaurant-search",
        query="pizza",
        city="new-york-ny",
    )


EXAMPLES = {
    "resy-restaurant-details": resy_restaurant_details,
    "resy-restaurant-search": resy_restaurant_search,
}
DEFAULT = ['resy-restaurant-details', 'resy-restaurant-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
