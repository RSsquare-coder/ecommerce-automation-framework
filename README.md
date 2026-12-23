# E-Commerce Automation Framework (Selenium + Pytest + CI/CD + AI-Assisted Testing)

A Selenium/Pytest automation framework for
[Automation Exercise](https://automationexercise.com), a practice online store.
It covers search, brand filtering and product pages, and is built with a Page Object Model, a
Jenkins pipeline, and two AI-assisted scripts powered by the Anthropic API.

## Why this project

It shows three things:

1. **A maintainable framework**, not a script — Page Object Model, explicit
   waits, data-driven tests, retry-safe clicks, structured logging, and
   HTML/screenshot reporting.
2. **CI/CD** — a `Jenkinsfile` that runs the suite headlessly and archives
   the reports.
3. **Applied AI in the QA workflow** — a test-case generator that turns a
   plain-English requirement into a framework-consistent Pytest stub, and a
   self-healing locator suggester for when the DOM shifts.

## Project structure

```
ecommerce-automation-framework/
├── pages/              # Page Object Model classes
│   ├── base_page.py
│   ├── home_page.py
│   ├── search_results_page.py
│   └── product_page.py
├── tests/
│   ├── conftest.py      # driver fixture, CLI options, failure screenshots
│   ├── test_search.py
│   └── test_product_details.py
├── data/
│   └── search_terms.json
├── utils/
│   ├── driver_factory.py
│   ├── config.py
│   └── logger.py
├── ai_tools/
│   ├── test_case_generator.py   # requirement (plain English) -> Pytest stub
│   └── locator_healer.py        # broken locator -> AI-suggested replacement
├── Jenkinsfile
├── pytest.ini
└── requirements.txt
```

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in ANTHROPIC_API_KEY if using ai_tools/
```

## Running tests

```bash
# Full suite, headless Chrome (default)
pytest

# Headed, for local debugging
pytest --headless=false

# Specific file
pytest tests/test_search.py -v
```

Reports land in `reports/report.html`; failure screenshots land in
`reports/screenshots/`.

## What the tests cover

- **Search (4 tests):** three searches with results and one with none.
- **Brand filter (1 test):** the results page shows the chosen brand.
- **Product details (2 tests):** the name and price match the search results,
  the product is in stock, and adding it to the cart shows a confirmation.

## CI/CD

- **Jenkins**: `Jenkinsfile` sets up a venv, installs dependencies, runs the
  suite, and publishes the HTML report + archives screenshots on failure.

## AI-assisted tooling

```bash
# Generate a new test stub from a plain-English requirement
python ai_tools/test_case_generator.py "verify searching for a product with special characters doesn't crash the results page"

# Get an AI-suggested locator when one breaks (call from a test/debug session)
python -c "
from utils.driver_factory import DriverFactory
from ai_tools.locator_healer import suggest_locator
d = DriverFactory.get_driver(headless=True)
d.get('https://automationexercise.com/products')
print(suggest_locator(d, 'product search box'))
d.quit()
"
```

Both are intentionally **suggest-and-review** tools, not silent auto-patchers
— generated code and locator suggestions are meant to be read and approved
before merging.

## Possible extensions

- Add a database/API validation layer (order confirmation → API → DB record).
- Parallelize with `pytest-xdist` (`pytest -n auto`) once suite size grows.
- Swap Chrome-only headless run for a small BrowserStack cross-browser matrix.
