# Resy Scraper API

Scrape Resy with a JSON API. This repo has working Python examples for DataGuru's Resy scraper APIs: Resy Restaurant Details and Resy Restaurant Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Resy APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Resy Restaurant Details](#resy-restaurant-details) | Get a Resy restaurant from its URL, including cuisine, price band, rating, descriptions and booking notes, address and coordinates, phone, website, social links, party sizes, guides it features in, photos and the open reservation times for a date and party size. | $0.0006 | [https://dataguru.cc/apis/resy-restaurant-details/](https://dataguru.cc/apis/resy-restaurant-details/) |
| [Resy Restaurant Search](#resy-restaurant-search) | Search Resy restaurants in a city, optionally by cuisine, name or keyword, and get matching restaurants with cuisine, price band, ratings, neighborhood, coordinates, phone, photos and the open reservation times for a date and party size. | $0.0006 | [https://dataguru.cc/apis/resy-restaurant-search/](https://dataguru.cc/apis/resy-restaurant-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/resy-scraper-api.git
cd resy-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py resy-restaurant-details
```

## Examples

Every example covers all 2 Resy APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O resy.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Resy Restaurant Details

Get a Resy restaurant from its URL, including cuisine, price band, rating, descriptions and booking notes, address and coordinates, phone, website, social links, party sizes, guides it features in, photos and the open reservation times for a date and party size.

- Endpoint: `POST https://api.dataguru.cc/api/v1/resy/restaurants/details`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/resy-restaurant-details/
- Documentation: https://dataguru.cc/documentation/resy-restaurant-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `date` | string | no | Date to check open reservation times for, YYYY-MM-DD (default today at the restaurant). |
| `party_size` | integer | no | Number of guests for the reservation times (1-20, default 2). |
| `restaurant_url` | string | yes | Full Resy restaurant URL (e.g. https://resy.com/cities/new-york-ny/venues/crazy-pizza). |

**Response fields:** `id`, `name`, `url`, `url_slug`, `cuisine`, `price_range`, `price_range_level`, `rating`, `rating_count`, `rating_scale`, `description`, `why_we_like_it`, `tagline`, `need_to_know`, `from_the_venue`, `large_party_message`, `address`, `neighborhood`, `city`, `latitude`, `longitude`, `time_zone`, `currency`, `phone`, `website`, `menu_url`, `social`, `min_party_size`, `max_party_size`, `restaurant_group`, `collections`, `awards`, `links`, `images`, `reopen_date`, `is_active`, `availability`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/resy/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://resy.com/cities/new-york-ny/venues/crazy-pizza"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "id": 85342,
  "name": "Crazy Pizza",
  "url": "https://resy.com/cities/new-york-ny/venues/crazy-pizza",
  "url_slug": "crazy-pizza",
  "cuisine": "Italian & Pizza",
  "price_range": "$$",
  "price_range_level": 2,
  "rating": 4.22,
  "rating_count": 602,
  "rating_scale": 5,
  "description": "Crazy Pizza brings its electrifying energy to SoHo, one of New York's most iconic neighborhoods. Here, Italian style meets entertainment, and pizza, thin, crispy, and spectacular, takes center stage in a truly unique experience.\n\nOpen every day, it's a go-to spot for a lively lunch, a gathering with friends, or a celebration worth remembering.\n\nEvery detail is designed to surprise: dynamic…",
  "why_we_like_it": "Head here for dinner and a show … or a show with dinner? At Crazy Pizza, pizzaiolos spin enormous rounds of pie dough above their heads right in front of you. The spot boasts tons of locations across the world, but this marks the very first stateside outpost.",
  "tagline": null,
  "need_to_know": "Friday and Saturday reservations from 7:00 PM onward are limited to guests 21+ and up.",
  "from_the_venue": null,
  "large_party_message": "For parties of 9 and larger, we offer a limited number of large party tables each evening with a $100 prix-fixe menu. Reservations for large groups can be booked by emailing name@example.com.",
  "address": {
    "full": "218 Lafayette St., New York, NY 10012, United States",
    "street": "218 Lafayette St.",
    "street_2": null,
    "city": "New York",
    "region": "NY",
    "postal_code": "10012",
    "country": "United States",
    "country_code": "US",
    "cross_streets": [
      "Spring Street",
      "Kenmare Street"
    ]
  },
  "neighborhood": "SoHo",
  "city": {
    "code": "ny",
    "url_slug": "new-york-ny"
  },
  "latitude": 40.722183,
  "longitude": -73.997787,
  "time_zone": "EST5EDT",
  "currency": "USD",
  "phone": "+1 555-0100",
  "website": "https://crazypizza.com/new-york-city/",
  "menu_url": null,
  "social": [
    {
      "network": "instagram",
      "handle": "crazypizz.nyc"
    }
  ],
  "min_party_size": 1,
  "max_party_size": 8,
  "restaurant_group": "Crazy Pizza",
  "collections": [
    {
      "name": "New York’s Best Pizza Spots",
      "description": "From wood-fired Neapolitan pies to old-school slice shops, here are some excellent places to eat pizza in the greater New York area."
    },
    {
      "name": "Events",
      "description": "A link to the events discovery page."
    }
  ],
  "awards": [],
  "links": [
    {
      "label": "Gift Cards",
      "url": "https://crazypizza.securetree.com/"
    }
  ],
  "images": [
    "https://image.resy.com/3/003/2/85342/fad28cd7ad549bd07cf185f76827979920febf96/jpg",
    "https://image.resy.com/3/003/2/85342/b89ff11d820284d3a718650a2ab3a35ec3669ec1/jpg",
    "https://image.resy.com/3/003/2/85342/0d39f1a493a9a6aaf47aecb35ece36ece7172835/jpg",
    "https://image.resy.com/3/003/2/85342/17390c821bc0d603cfd5ba5e49608e0c57a7e484/jpg",
    "https://image.resy.com/3/003/2/85342/1d4b6f1c458438eff39782c3f1565f1cc0fb0893/jpg"
  ],
  "reopen_date": null,
  "is_active": true,
  "availability": {
    "date": "2026-12-15",
    "party_size": 2,
    "times": [
      {
        "time": "12:00",
        "start": "2026-12-15 12:00:00",
        "end": "2026-12-15 13:30:00",
        "seating_type": "Bar"
      },
      {
        "time": "12:00",
        "start": "2026-12-15 12:00:00",
        "end": "2026-12-15 13:30:00",
        "seating_type": "Dining Room"
      }
    ],
    "times_count": 56,
    "status": "available"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Resy Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Resy Restaurant Search

Search Resy restaurants in a city, optionally by cuisine, name or keyword, and get matching restaurants with cuisine, price band, ratings, neighborhood, coordinates, phone, photos and the open reservation times for a date and party size.

- Endpoint: `POST https://api.dataguru.cc/api/v1/resy/restaurants/search`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/resy-restaurant-search/
- Documentation: https://dataguru.cc/documentation/resy-restaurant-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `city` | string | no | Resy city as a code ("ny", "la", "chi"), city slug ("new-york-ny") or name ("Miami"). Default ny. |
| `date` | string | no | Date to check open reservation times for, YYYY-MM-DD (default today in the city). |
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `20`. |
| `party_size` | integer | no | Number of guests for the reservation times (1-20, default 2). |
| `query` | string | no | Optional cuisine, restaurant name or keyword, e.g. "italian" or "sushi". Leave empty to list restaurants in the city. |

**Response fields:** `query`, `city`, `date`, `party_size`, `total_results`, `results_count`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/resy/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "pizza", "city": "new-york-ny"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "pizza",
  "city": {
    "name": "New York",
    "code": "ny",
    "url_slug": "new-york-ny",
    "country_code": "US",
    "time_zone": "EST5EDT"
  },
  "date": "2026-12-15",
  "party_size": 2,
  "total_results": 82,
  "results_count": 20,
  "results": [
    {
      "id": 85342,
      "name": "Crazy Pizza",
      "url": "https://resy.com/cities/new-york-ny/venues/crazy-pizza",
      "url_slug": "crazy-pizza",
      "cuisine": [
        "Italian & Pizza"
      ],
      "price_range": "$$",
      "price_range_level": 2,
      "rating": 4.22,
      "rating_count": 602,
      "neighborhood": "SoHo",
      "locality": "New York",
      "region": "NY",
      "country": "United States",
      "city": "New York",
      "city_code": "ny",
      "latitude": 40.722183,
      "longitude": -73.997787,
      "distance_miles": 0.78,
      "phone": "+1 555-0100",
      "currency": "USD",
      "max_party_size": 8,
      "description": "Head here for dinner and a show … or a show with dinner? At Crazy Pizza, pizzaiolos spin enormous rounds of pie dough above their heads right in front of you. The spot boasts tons of locations across the world, but this marks the very first stateside outpost.",
      "collections": [
        "New York’s Best Pizza Spots",
        "Events"
      ],
      "images": [
        "https://image.resy.com/3/003/2/85342/fad28cd7ad549bd07cf185f76827979920febf96/jpg/640x360",
        "https://image.resy.com/3/003/2/85342/b89ff11d820284d3a718650a2ab3a35ec3669ec1/jpg/640x360",
        "https://image.resy.com/3/003/2/85342/0d39f1a493a9a6aaf47aecb35ece36ece7172835/jpg/640x360",
        "https://image.resy.com/3/003/2/85342/17390c821bc0d603cfd5ba5e49608e0c57a7e484/jpg/640x360",
        "https://image.resy.com/3/003/2/85342/1d4b6f1c458438eff39782c3f1565f1cc0fb0893/jpg/640x360"
      ],
      "available_times": [
        {
          "time": "12:00",
          "start": "2026-12-15 12:00:00",
          "end": "2026-12-15 13:30:00",
          "seating_type": "Bar"
        },
        {
          "time": "12:00",
          "start": "2026-12-15 12:00:00",
          "end": "2026-12-15 13:30:00",
          "seating_type": "Dining Room"
        }
      ],
      "available_times_count": 56
    },
    {
      "id": 97782,
      "name": "Angelo's Pizza",
      "url": "https://resy.com/cities/new-york-ny/venues/angelos-pizza",
      "url_slug": "angelos-pizza",
      "cuisine": [
        "Italian & Pizza"
      ],
      "price_range": "$",
      "price_range_level": 1,
      "rating": 4.75,
      "rating_count": 48,
      "neighborhood": "Midtown",
      "locality": "New York",
      "region": "NY",
      "country": "United States",
      "city": "New York",
      "city_code": "ny",
      "latitude": 40.76402,
      "longitude": -73.983322,
      "distance_miles": 3.74,
      "phone": "+1 555-0100",
      "currency": "USD",
      "max_party_size": 12,
      "description": "Coal-oven pies take center stage at this Midtown pizzeria, ideal for a pre- or post-show meal.",
      "collections": [
        "Book Tonight",
        "New on Resy"
      ],
      "images": [
        "https://image.resy.com/3/003/2/97782/cf4346f56b939f12a479baf3bc933615e307e8ae/jpg/640x360",
        "https://image.resy.com/3/003/2/97782/cf599e5fdd832060a50e0d1494c9b5932653c54a/jpg/640x360",
        "https://image.resy.com/3/003/2/97782/224e81e3e3bc74b16d4416cfea6576c45e78ef43/jpg/640x360",
        "https://image.resy.com/3/003/2/97782/fc648c25cc15c0baf61e444988727fb4e895f70c/jpg/640x360",
        "https://image.resy.com/3/003/2/97782/a3a955f0efca1612fbb3ce26acde08b51c211f3f/jpg/640x360"
      ],
      "available_times": [
        {
          "time": "16:00",
          "start": "2026-12-15 16:00:00",
          "end": "2026-12-15 17:30:00",
          "seating_type": "Dining Room"
        },
        {
          "time": "16:15",
          "start": "2026-12-15 16:15:00",
          "end": "2026-12-15 17:45:00",
          "seating_type": "Dining Room"
        }
      ],
      "available_times_count": 43
    },
    {
      "id": 59213,
      "name": "Kesté Pizza & Vino",
      "url": "https://resy.com/cities/new-york-ny/venues/keste-pizza-and-vino",
      "url_slug": "keste-pizza-and-vino",
      "cuisine": [
        "Italian & Pizza"
      ],
      "price_range": "$",
      "price_range_level": 1,
      "rating": 4.68,
      "rating_count": 1177,
      "neighborhood": "New York",
      "locality": "New York",
      "region": "NY",
      "country": "United States",
      "city": "New York",
      "city_code": "ny",
      "latitude": 40.709951,
      "longitude": -74.004969,
      "distance_miles": 0.2,
      "phone": "+1 555-0100",
      "currency": "USD",
      "max_party_size": 40,
      "description": "In a city known for its pizzerias, Kesté stands out. Chef-proprietor Roberto Caporuscio studied pizza-making in Naples, opened his first Kesté (the name is Neapolitan dialect for “this is it”) in Manhattan in 2009, and is U.S. president of Italy’s Pizza Academy Foundation — which makes sure that pizza is made right around the world. All his pies (which include gluten-free options) are…",
      "collections": [
        "Where to Dine with a Crew in New York",
        "New York’s Best Pizza Spots"
      ],
      "images": [
        "https://image.resy.com/3/003/2/59213/cca4463bbfd3d8be49b8330f3464bbd61f063c75/jpg/640x360",
        "https://image.resy.com/3/003/2/59213/e78a8180969a40eec01f9f7a492ddc98b3295d1f/jpg/640x360",
        "https://image.resy.com/3/003/2/59213/0cbfc73ec969ee55dcd77987efb30f2ce0685eb1/jpg/640x360",
        "https://image.resy.com/3/003/2/59213/a37979457ec6ffc23bddc446a362eed885e7f4a6/jpg/640x360",
        "https://image.resy.com/3/003/2/59213/ca140d65877f3d58e7ff60f367489f55533998b3/jpg/640x360"
      ],
      "available_times": [
        {
          "time": "11:00",
          "start": "2026-12-15 11:00:00",
          "end": "2026-12-15 12:30:00",
          "seating_type": "Dining Room"
        },
        {
          "time": "11:00",
          "start": "2026-12-15 11:00:00",
          "end": "2026-12-15 12:30:00",
          "seating_type": "Table"
        }
      ],
      "available_times_count": 101
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Resy Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
