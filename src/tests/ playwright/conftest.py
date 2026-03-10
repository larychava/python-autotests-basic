import pytest
from playwright.sync_api import sync_playwright

pytestmark = pytest.mark.playwright

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        context = browser.new_context(
            viewport={"width": 1600, "height": 1000}
        )
        page = context.new_page()
        yield page
        browser.close()