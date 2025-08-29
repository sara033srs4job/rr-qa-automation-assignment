import os
import logging
import pytest
from playwright.sync_api import sync_playwright
from utils.logging_config import configure_logging

BASE_URL = os.getenv("BASE_URL", "https://tmdb-discover.surge.sh")

@pytest.fixture(scope="session", autouse=True)
def _init_logging():
    os.makedirs("logs", exist_ok=True)
    os.makedirs("screenshots", exist_ok=True)
    configure_logging("logs/test_run.log")
    logging.getLogger(__name__).info("Logging initialized")

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture(scope="session")
def context(browser):
    ctx = browser.new_context()
    yield ctx
    ctx.close()

@pytest.fixture(scope="session")
def page(context):
    page = context.new_page()
    page.goto(BASE_URL, wait_until="load")
    return page

# --- Attach screenshot on failure + API log to HTML report ---
def _attach_png_to_report(rep, path):
    try:
        from pytest_html import extras
        rep.extra = getattr(rep, "extra", [])
        rep.extra.append(extras.png(path))
    except Exception:
        pass

@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    # make result available to fixtures
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

@pytest.fixture(autouse=True)
def screenshot_on_failure(request, page):
    yield
    # Only on actual test phase failure
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        name = request.node.name.replace("/", "_")
        path = f"screenshots/{name}.png"
        page.screenshot(path=path, full_page=True)
        _attach_png_to_report(request.node.rep_call, path)
