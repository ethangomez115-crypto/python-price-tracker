# Python Price Tracker

A configurable price-monitoring script for product pages you are permitted to access. It fetches a page, extracts a price using a CSS selector, compares it with an optional target and stores history in CSV.

## Features
- Track multiple product URLs from a JSON file
- Configure each site's price CSS selector
- Store timestamped price history in CSV
- Report when a price falls below a target
- Polite delay between requests and a descriptive User-Agent

## Install and run
```bash
pip install -r requirements.txt
cp products.example.json products.json
# Edit products.json with product URLs and selectors
python tracker.py
```

Each entry needs `name`, `url`, and `price_selector`. `target_price` is optional. Selectors can be tested in browser developer tools.

## Responsible use
Check site terms and robots policy before automated requests. Respect rate limits; do not bypass access controls or track pages requiring login. JavaScript-rendered prices are not visible to this requests-based version.

## License
MIT