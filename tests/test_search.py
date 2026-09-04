"""
Search flow tests: covers valid searches, a no-results search, and
brand filtering on automationexercise.com's product catalog.
"""

import json
import os
import pytest

from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "search_terms.json")
with open(DATA_PATH) as f:
    TEST_DATA = json.load(f)


@pytest.mark.parametrize("case", TEST_DATA["valid_searches"], ids=lambda c: c["keyword"])
def test_valid_search_returns_results(driver, case):
    home = HomePage(driver).load()
    home.search_for(case["keyword"])

    results = SearchResultsPage(driver)
    assert results.get_result_count() > 0, f"Expected results for '{case['keyword']}'"

    titles = results.get_result_titles()
    assert any(
        keyword_token.lower() in title.lower()
        for title in titles
        for keyword_token in case["keyword"].split()
    ), "None of the result titles matched the search keyword"


@pytest.mark.parametrize("case", TEST_DATA["invalid_searches"], ids=lambda c: c["keyword"])
def test_invalid_search_returns_no_results(driver, case):
    home = HomePage(driver).load()
    home.search_for(case["keyword"])

    results = SearchResultsPage(driver)
    assert results.get_result_count() == 0, "Expected zero results for a nonsense search term"


@pytest.mark.parametrize("case", TEST_DATA["brand_filter_cases"], ids=lambda c: c["keyword"])
def test_brand_filter_narrows_results(driver, case):
    home = HomePage(driver).load()
    home.search_for(case["keyword"])

    results = SearchResultsPage(driver)
    results.filter_by_brand(case["brand"])

    assert case["brand"].lower() in results.get_page_heading().lower(), (
        f"Expected the results heading to reflect the '{case['brand']}' brand filter"
    )
    assert results.get_result_count() > 0, f"Expected results for brand '{case['brand']}'"
