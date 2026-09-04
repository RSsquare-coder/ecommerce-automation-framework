"""
Driver Factory
--------------
Centralizes WebDriver creation so tests never instantiate a browser directly.
Supports Chrome (default) and Firefox, headless or headed, controlled via
env vars or CLI flags wired through conftest.py.
"""

import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService


class DriverFactory:
    """Factory responsible for creating and configuring WebDriver instances."""

    @staticmethod
    def get_driver(browser: str = "chrome", headless: bool = True):
        browser = browser.lower()

        if browser == "chrome":
            options = ChromeOptions()
            if headless:
                options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
            options.add_argument("--disable-gpu")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            # Reduce automation fingerprint (Amazon is sensitive to bot signals)
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option("useAutomationExtension", False)
            options.add_argument(
                "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
            )

            driver = webdriver.Chrome(
                service=ChromeService(ChromeDriverManager().install()),
                options=options,
            )
            driver.execute_cdp_cmd(
                "Page.addScriptToEvaluateOnNewDocument",
                {
                    "source": """
                        Object.defineProperty(navigator, 'webdriver', {get: () => undefined})
                    """
                },
            )
            # automationexercise.com is ad-monetized; ad creatives occasionally render as
            # full-page interstitials that intercept clicks. Block the ad network so pages
            # load without them instead of chasing arbitrary ad-creative DOMs.
            driver.execute_cdp_cmd("Network.enable", {})
            driver.execute_cdp_cmd(
                "Network.setBlockedURLs",
                {
                    "urls": [
                        "*doubleclick.net/*",
                        "*googlesyndication.com/*",
                        "*googleadservices.com/*",
                        "*google-analytics.com/*",
                        "*googletagmanager.com/*",
                        "*adservice.google.com/*",
                    ]
                },
            )

        elif browser == "firefox":
            options = FirefoxOptions()
            if headless:
                options.add_argument("--headless")
            driver = webdriver.Firefox(
                service=FirefoxService(GeckoDriverManager().install()),
                options=options,
            )

        else:
            raise ValueError(f"Unsupported browser: {browser}")

        driver.implicitly_wait(0)  # we use explicit waits everywhere instead
        driver.maximize_window()
        return driver
