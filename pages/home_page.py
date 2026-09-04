from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import Config


class HomePage(BasePage):
    PRODUCTS_LINK = (By.CSS_SELECTOR, "a[href='/products']")
    SEARCH_BOX = (By.ID, "search_product")
    SEARCH_BUTTON = (By.ID, "submit_search")

    def load(self):
        self.open(Config.BASE_URL)
        return self

    def search_for(self, keyword: str):
        self.click(self.PRODUCTS_LINK)
        self.type_text(self.SEARCH_BOX, keyword)
        self.click(self.SEARCH_BUTTON)
        return self
