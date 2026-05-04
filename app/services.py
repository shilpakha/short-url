# app/services.py
from app.store import url_store, click_store
from app.utils import generate_short_code
import os

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")

def create_short_url(long_url: str) -> str:
    """Create a short URL for the given long URL."""
    short_code = generate_short_code()

    while short_code in url_store:
        short_code = generate_short_code()

 
    url_store[short_code] = str(long_url)
    click_store[short_code] = 0

    return f"{BASE_URL}/{short_code}"

def get_long_url(short_code: str):
    """Retrieve the long URL associated with the given short code."""
    return url_store.get(short_code)

def increment_click(short_code: str):
    """Increment the click count for the given short code."""
    if short_code in click_store:
        click_store[short_code] += 1

def get_stats(short_code: str):
    """Retrieve the statistics for the given short code.    """
    if short_code not in url_store:
        return None
    return {
        "long_url": url_store[short_code],
        "clicks": click_store.get(short_code, 0)
    }