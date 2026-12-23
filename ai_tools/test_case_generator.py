"""
AI-Assisted Test Case Generator
--------------------------------
Takes a plain-English requirement (e.g. "user should see an error when
searching for a product that doesn't exist") and asks Claude to generate
a runnable Pytest test stub that follows this framework's Page Object
conventions (HomePage, SearchResultsPage, ProductPage).

This demonstrates AI-augmented test authoring: instead of hand-writing
every test, a QA engineer can describe the requirement and get a
framework-consistent first draft to review and refine.

Usage:
    python ai_tools/test_case_generator.py "requirement text here"

Requires ANTHROPIC_API_KEY set in .env or environment.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from anthropic import Anthropic
from utils.config import Config
from utils.logger import get_logger

logger = get_logger("ai_test_generator")

SYSTEM_PROMPT = """You are a senior SDET generating Pytest test stubs for an existing
Selenium framework. Follow these conventions exactly:

- Page objects already exist: HomePage (home.load(), home.search_for(keyword)),
  SearchResultsPage (get_result_count(), get_result_titles(), click_result(index),
  filter_by_brand(brand), get_page_heading(), get_result_prices_as_ints()), ProductPage
  (get_title(), get_price(), is_add_to_cart_visible(), add_to_cart(),
  is_added_to_cart_message_visible(), get_availability_text()).
- Tests use a `driver` pytest fixture (already defined in conftest.py) — do not
  create a driver yourself.
- Import page objects with: from pages.home_page import HomePage (etc).
- Output ONLY valid Python code for the test function(s), no markdown fences,
  no explanation text before or after.
- Use clear assertion messages.
- Function names must start with test_.
"""


def generate_test_stub(requirement: str) -> str:
    if not Config.ANTHROPIC_API_KEY:
        raise EnvironmentError(
            "ANTHROPIC_API_KEY not set. Add it to your .env file to use this tool."
        )

    client = Anthropic(api_key=Config.ANTHROPIC_API_KEY)

    logger.info(f"Generating test stub for requirement: {requirement}")
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=800,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": f"Requirement: {requirement}"}],
    )

    code = "".join(block.text for block in response.content if block.type == "text")
    return code.strip()


def save_generated_test(code: str, filename: str = "test_ai_generated.py"):
    out_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)), "tests", filename
    )
    header = (
        "# --- AI-generated test stub ---\n"
        "# Reviewed and adjusted manually before merging into the suite.\n\n"
    )
    with open(out_path, "w") as f:
        f.write(header + code + "\n")
    logger.info(f"Saved generated test to {out_path}")
    return out_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: python ai_tools/test_case_generator.py "requirement text"')
        sys.exit(1)

    requirement_text = " ".join(sys.argv[1:])
    generated_code = generate_test_stub(requirement_text)
    print(generated_code)
    save_generated_test(generated_code)
