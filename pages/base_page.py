"""
BasePage
--------
Every page object inherits from this. Wraps raw Selenium calls with
explicit waits, retries, and consistent logging so individual page
classes stay declarative (locators + actions only).
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    ElementClickInterceptedException,
    StaleElementReferenceException,
)
from utils.config import Config
from utils.logger import get_logger

logger = get_logger(__name__)


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def open(self, url: str):
        logger.info(f"Navigating to {url}")
        self.driver.get(url)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator, retries: int = 2):
        """Click with a short retry loop to absorb intercepted/stale clicks,
        which are common on Amazon due to sticky headers and dynamic overlays."""
        last_exc = None
        for attempt in range(retries + 1):
            try:
                el = self.wait.until(EC.element_to_be_clickable(locator))
                el.click()
                return
            except (ElementClickInterceptedException, StaleElementReferenceException) as exc:
                last_exc = exc
                logger.warning(f"Click retry {attempt + 1} on {locator}: {exc.__class__.__name__}")
                self.driver.execute_script("window.scrollBy(0, -150);")
        raise last_exc

    def type_text(self, locator, text: str, clear_first: bool = True):
        el = self.find(locator)
        if clear_first:
            el.clear()
        el.send_keys(text)

    def get_text(self, locator) -> str:
        return self.find(locator).text.strip()

    def is_visible(self, locator, timeout: int = None) -> bool:
        try:
            wait = WebDriverWait(self.driver, timeout or Config.EXPLICIT_WAIT)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_for_url_contains(self, fragment: str, timeout: int = None):
        wait = WebDriverWait(self.driver, timeout or Config.EXPLICIT_WAIT)
        wait.until(EC.url_contains(fragment))
