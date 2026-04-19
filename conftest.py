from playwright.sync_api import sync_playwright
import pytest

#@pytest.fixture(params=["chromium","firefox","webkit"])
@pytest.fixture
def page(request):
    #browser_name = request.param
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        """
        if browser_name=="chromium":
            browser = p.chromium.launch(headless=False)
            
        elif browser_name=="firefox":
            browser = p.firefox.launch(headless=False)
        else:
            browser = p.webkit.launch(headless=False)"""
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()


