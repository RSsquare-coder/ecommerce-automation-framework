from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SearchResultsPage(BasePage):
    HEADING = (By.CSS_SELECTOR, ".features_items h2.title")
    RESULT_ITEMS = (By.CSS_SELECTOR, ".features_items .product-image-wrapper")
    RESULT_TITLES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    RESULT_PRICES = (By.CSS_SELECTOR, ".features_items .productinfo h2")
    VIEW_PRODUCT_LINKS = (By.CSS_SELECTOR, ".features_items .choose a")

    def get_page_heading(self) -> str:
        return self.get_text(self.HEADING)

    def get_result_count(self) -> int:
        self.find(self.HEADING)  # wait for the results section to render
        return len(self.driver.find_elements(*self.RESULT_ITEMS))

    def get_result_titles(self):
        return [el.text.strip() for el in self.driver.find_elements(*self.RESULT_TITLES) if el.text.strip()]

    def click_result(self, index: int = 0):
        links = self.driver.find_elements(*self.VIEW_PRODUCT_LINKS)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", links[index])
        links[index].click()
        return links

    def filter_by_brand(self, brand: str):
        locator = (By.CSS_SELECTOR, f"div.brands-name a[href='/brand_products/{brand}']")
        self.click(locator)
        return self

    def get_result_prices_as_ints(self):
        prices = []
        for el in self.driver.find_elements(*self.RESULT_PRICES):
            digits = "".join(ch for ch in el.text if ch.isdigit())
            if digits:
                prices.append(int(digits))
        return prices
