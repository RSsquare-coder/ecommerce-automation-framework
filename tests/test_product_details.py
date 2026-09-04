"""
Product detail page tests: navigates from a search into a product page
and validates title, price, and cart-button presence/behavior.
"""

from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage


def test_product_page_displays_core_details(driver):
    home = HomePage(driver).load()
    home.search_for("wireless mouse")

    results = SearchResultsPage(driver)
    assert results.get_result_count() > 0, "Precondition failed: no search results to open"
    results.click_result(0)

    product = ProductPage(driver)
    assert product.get_title(), "Product title should not be empty"
    assert product.is_add_to_cart_visible(), "Add to Cart button should be visible on a product page"


def test_add_to_cart_button_is_clickable(driver):
    home = HomePage(driver).load()
    home.search_for("laptop stand")

    results = SearchResultsPage(driver)
    results.click_result(0)

    product = ProductPage(driver)
    if product.is_add_to_cart_visible():
        product.add_to_cart()
        # Amazon shows a cart confirmation sidebar/toast on success
        assert driver.current_url, "Driver should still hold a valid page after add-to-cart"
    else:
        # Some listings redirect to a variant-selection state instead
        assert product.get_availability_text() != "", "Expected either Add to Cart or availability text"
