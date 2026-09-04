# E-Commerce Automation Framework (Selenium + Pytest + CI/CD + AI-Assisted Testing)

A Selenium/Pytest automation framework targeting Amazon's search, filter, and
product-detail flows — built with a Page Object Model, CI/CD integration
(Jenkins + GitHub Actions), and two AI-assisted tooling scripts powered by the
Anthropic API.

## Why this project

Most portfolio automation projects stop at "Selenium clicks some buttons."
This one is scoped to show three things a hiring manager screens for:

1. **A maintainable framework**, not a script — Page Object Model, explicit
   waits, data-driven tests, retry-safe clicks, structured logging, and
   HTML/screenshot reporting.
2. **CI/CD ownership** — a working `Jenkinsfile` and a GitHub Actions
   workflow, both running the suite headlessly and archiving reports.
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
├── .github/workflows/ci.yml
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

## Scope note on Amazon

Amazon actively fingerprints and blocks bot-like traffic on login and
checkout. This framework deliberately scopes to **search → filter → product
detail → add-to-cart button state**, which is realistic to automate reliably
without tripping CAPTCHA/bot-detection walls. This is a design decision worth
stating directly in interviews — it shows judgment about what's safe and
useful to automate on a real production site versus a sandboxed demo app.

## CI/CD

- **Jenkins**: `Jenkinsfile` sets up a venv, installs dependencies, runs the
  suite, and publishes the HTML report + archives screenshots on failure.
- **GitHub Actions**: `.github/workflows/ci.yml` runs on every push/PR to
  `main` plus a nightly scheduled run, uploading the report as a build
  artifact.

## AI-assisted tooling

```bash
# Generate a new test stub from a plain-English requirement
python ai_tools/test_case_generator.py "verify searching for a product with special characters doesn't crash the results page"

# Get an AI-suggested locator when one breaks (call from a test/debug session)
python -c "
from utils.driver_factory import DriverFactory
from ai_tools.locator_healer import suggest_locator
d = DriverFactory.get_driver(headless=True)
d.get('https://www.amazon.in')
print(suggest_locator(d, 'main search input box'))
d.quit()
"
```

Both are intentionally **suggest-and-review** tools, not silent auto-patchers
— generated code and locator suggestions are meant to be read and approved
before merging, which is the defensible way to talk about "AI in testing" in
an interview without overclaiming autonomous behavior.

## Possible extensions

- Add a database/API validation layer (order confirmation → API → DB record).
- Parallelize with `pytest-xdist` (`pytest -n auto`) once suite size grows.
- Swap Chrome-only headless run for a small BrowserStack cross-browser matrix.
