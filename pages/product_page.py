from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    PRODUCT_TITLE = (By.ID, "productTitle")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "span.a-price span.a-offscreen")
    ADD_TO_CART_BUTTON = (By.ID, "add-to-cart-button")
    AVAILABILITY = (By.ID, "availability")

    def get_title(self) -> str:
        return self.get_text(self.PRODUCT_TITLE)

    def get_price(self) -> str:
        return self.get_text(self.PRODUCT_PRICE)

    def is_add_to_cart_visible(self) -> bool:
        return self.is_visible(self.ADD_TO_CART_BUTTON)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)
        return self

    def get_availability_text(self) -> str:
        return self.get_text(self.AVAILABILITY) if self.is_visible(self.AVAILABILITY) else ""
