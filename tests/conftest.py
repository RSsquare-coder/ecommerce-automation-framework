import os
import sys
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.driver_factory import DriverFactory
from utils.config import Config
from utils.logger import get_logger

logger = get_logger("conftest")


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=Config.BROWSER)
    parser.addoption("--headless", action="store", default=str(Config.HEADLESS))


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless").lower() == "true"

    logger.info(f"Starting {browser} driver (headless={headless})")
    drv = DriverFactory.get_driver(browser=browser, headless=headless)
    yield drv

    logger.info("Quitting driver")
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the HTML report on failure."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            screenshot_dir = os.path.join(
                os.path.dirname(os.path.dirname(__file__)), "reports", "screenshots"
            )
            os.makedirs(screenshot_dir, exist_ok=True)
            path = os.path.join(screenshot_dir, f"{item.name}.png")
            driver.save_screenshot(path)
            logger.error(f"Test failed, screenshot saved to {path}")
