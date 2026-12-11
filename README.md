# Resy Scraper API

Scrape Resy with a JSON API. This repo has working Python examples for DataGuru's Resy scraper APIs: Resy Restaurant Details and Resy Restaurant Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Resy APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Resy Restaurant Details](#resy-restaurant-details) | Get a Resy restaurant from its URL, including cuisine, price band, rating, descriptions and booking notes, address and coordinates, phone, website, social links, party sizes, guides it features in, photos and the open reservation times for a date and party size. | $0.0022 | [https://dataguru.cc/apis/resy-restaurant-details/](https://dataguru.cc/apis/resy-restaurant-details/) |
| [Resy Restaurant Search](#resy-restaurant-search) | Search Resy restaurants in a city, optionally by cuisine, name or keyword, and get matching restaurants with cuisine, price band, ratings, neighborhood, coordinates, phone, photos and the open reservation times for a date and party size. | $0.0012 | [https://dataguru.cc/apis/resy-restaurant-search/](https://dataguru.cc/apis/resy-restaurant-search/) |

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
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "id": 0,
  "name": "string",
  "url": "https://example.com/...",
  "url_slug": "https://example.com/...",
  "cuisine": "string",
  "price_range": "string",
  "price_range_level": 0,
  "rating": 0.0,
  "rating_count": 0,
  "rating_scale": 0,
  "description": "string",
  "why_we_like_it": "string",
  "tagline": "string",
  "need_to_know": "string",
  "from_the_venue": "string",
  "large_party_message": "string",
  "address": {
    "full": "string",
    "street": "string",
    "street_2": "string",
    "city": "string",
    "region": "string",
    "postal_code": "string",
    "country": "string",
    "country_code": "string",
    "cross_streets": [
      "string"
    ]
  },
  "neighborhood": "string",
  "city": {
    "code": "string",
    "url_slug": "https://example.com/..."
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "time_zone": "string",
  "currency": "USD",
  "phone": "string",
  "website": "string",
  "menu_url": "https://example.com/...",
  "social": [
    {
      "network": "string",
      "handle": "string"
    }
  ],
  "min_party_size": 0,
  "max_party_size": 0,
  "restaurant_group": "string",
  "collections": [
    {
      "name": "string",
      "description": "string"
    }
  ],
  "awards": [
    "string"
  ],
  "links": [
    {
      "label": "string",
      "url": "https://example.com/..."
    }
  ],
  "images": [
    "string"
  ],
  "reopen_date": "2026-01-01T12:00:00Z",
  "is_active": false,
  "availability": {
    "date": "2026-01-01T12:00:00Z",
    "party_size": 0,
    "status": "available",
    "times_count": 0,
    "times": [
      {
        "time": "string",
        "start": "string",
        "end": "string",
        "seating_type": "string"
      }
    ]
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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "query": "string",
  "city": {
    "name": "string",
    "code": "string",
    "url_slug": "https://example.com/...",
    "country_code": "string",
    "time_zone": "string"
  },
  "date": "2026-01-01T12:00:00Z",
  "party_size": 0,
  "total_results": 0,
  "results_count": 0,
  "results": [
    {
      "id": 0,
      "name": "string",
      "url": "https://example.com/...",
      "url_slug": "https://example.com/...",
      "cuisine": [
        "string"
      ],
      "price_range": "string",
      "price_range_level": 0,
      "rating": 0.0,
      "rating_count": 0,
      "neighborhood": "string",
      "locality": "string",
      "region": "string",
      "country": "string",
      "city": "string",
      "city_code": "string",
      "latitude": 0.0,
      "longitude": 0.0,
      "distance_miles": 0.0,
      "phone": "string",
      "currency": "USD",
      "max_party_size": 0,
      "description": "string",
      "collections": [
        "string"
      ],
      "images": [
        "string"
      ],
      "available_times": [
        {
          "time": "string",
          "start": "string",
          "end": "string",
          "seating_type": "string"
        }
      ],
      "available_times_count": 0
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
