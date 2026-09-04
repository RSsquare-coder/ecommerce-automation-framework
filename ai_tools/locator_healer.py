"""
Self-Healing Locator Helper
----------------------------
When a locator breaks (e.g. Amazon changes a CSS class), this pulls the
current page's relevant HTML snippet and asks Claude to suggest a
replacement locator. This is a *review-and-approve* tool, not a silent
auto-fixer: it logs a suggestion for a human to verify and update in the
page object, which is the defensible way to describe "AI self-healing"
in an interview (no black-box auto-patching of production test code).

Usage (from within a test/page object on a caught NoSuchElementException):
    from ai_tools.locator_healer import suggest_locator
    suggestion = suggest_locator(driver, "Add to Cart button", failed_locator="#add-to-cart-button")
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from anthropic import Anthropic
from utils.config import Config
from utils.logger import get_logger

logger = get_logger("locator_healer")

SYSTEM_PROMPT = """You are a Selenium locator expert. Given a snippet of HTML and a
description of the element that a test is trying to find, suggest ONE robust
Selenium locator (prefer CSS selector, fall back to XPath only if necessary).
Respond in this exact format, nothing else:

LOCATOR_TYPE: <By.CSS_SELECTOR or By.XPATH or By.ID>
LOCATOR_VALUE: <the selector string>
CONFIDENCE: <low/medium/high>
REASON: <one sentence>
"""


def suggest_locator(driver, element_description: str, failed_locator: str = "", html_limit: int = 6000) -> str:
    if not Config.ANTHROPIC_API_KEY:
        raise EnvironmentError(
            "ANTHROPIC_API_KEY not set. Add it to your .env file to use this tool."
        )

    client = Anthropic(api_key=Config.ANTHROPIC_API_KEY)
    page_html = driver.page_source[:html_limit]

    logger.warning(
        f"Locator failed ({failed_locator or 'unknown'}) for '{element_description}'. "
        "Requesting AI suggestion — verify before updating the page object."
    )

    user_msg = (
        f"Element I'm looking for: {element_description}\n"
        f"Previously used, now-failing locator: {failed_locator or 'N/A'}\n\n"
        f"Page HTML (truncated):\n{page_html}"
    )

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_msg}],
    )

    suggestion = "".join(block.text for block in response.content if block.type == "text").strip()
    logger.info(f"AI locator suggestion:\n{suggestion}")
    return suggestion
