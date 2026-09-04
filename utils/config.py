"""
Config
------
Single source of truth for environment-driven settings so nothing is
hardcoded inside tests or page objects.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://automationexercise.com")
    BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "15"))
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
