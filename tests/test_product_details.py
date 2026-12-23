"""
Product detail page tests: open a product from the search results, then
check its details and that it can be added to the cart.
"""

import re

from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.search_results_page import SearchResultsPage

SEARCH_KEYWORD = "top"


def open_first_result(driver):
    """Search, open the first product, and return its page and listed name and price."""
    HomePage(driver).load().search_for(SEARCH_KEYWORD)

    results = SearchResultsPage(driver)
    results.wait_for_url_contains("search=")
    assert results.get_result_count() > 0, "Precondition failed: no search results to open"
    listed_title = results.get_result_titles()[0]
    listed_price = results.get_result_prices_as_ints()[0]

    results.click_result(0)
    results.wait_for_url_contains("/product_details/")
    return ProductPage(driver), listed_title, listed_price


def test_product_page_displays_core_details(driver):
    product, listed_title, listed_price = open_first_result(driver)

    assert product.get_title() == listed_title, "Product name should match the search results"
    price = int(re.sub(r"\D", "", product.get_price()))
    assert price == listed_price, "Product price should match the search results"
    assert "In Stock" in product.get_availability_text(), "Product should show as in stock"
    assert product.is_add_to_cart_visible(), "Add to cart button should be visible"


def test_add_to_cart_shows_confirmation(driver):
    product, _, _ = open_first_result(driver)

    product.add_to_cart()

    assert product.is_added_to_cart_message_visible(), "Expected the 'Added!' message after adding to cart"
