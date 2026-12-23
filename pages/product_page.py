from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    PRODUCT_TITLE = (By.CSS_SELECTOR, ".product-information h2")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product-information > span > span")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, ".product-information button.cart")
    AVAILABILITY = (By.XPATH, "//div[@class='product-information']/p[contains(., 'Availability:')]")
    ADDED_TO_CART_HEADING = (By.CSS_SELECTOR, "#cartModal.show .modal-title")

    def get_title(self) -> str:
        return self.get_text(self.PRODUCT_TITLE)

    def get_price(self) -> str:
        return self.get_text(self.PRODUCT_PRICE)

    def is_add_to_cart_visible(self) -> bool:
        return self.is_visible(self.ADD_TO_CART_BUTTON)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)
        return self

    def is_added_to_cart_message_visible(self) -> bool:
        return self.is_visible(self.ADDED_TO_CART_HEADING)

    def get_availability_text(self) -> str:
        return self.get_text(self.AVAILABILITY) if self.is_visible(self.AVAILABILITY) else ""
