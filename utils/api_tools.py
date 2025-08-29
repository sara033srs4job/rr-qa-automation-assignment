import json
from typing import Callable
from playwright.sync_api import Page, Response

def expect_api_success(page: Page, trigger: Callable, url_pattern: str = "**/*"):
    """
    Waits for the *next* XHR/fetch matching pattern after `trigger()`,
    asserts 2xx and returns JSON (if any).
    """
    with page.expect_response(url_pattern) as resp_info:
        trigger()
    resp: Response = resp_info.value

    assert resp.ok, f"API not OK: {resp.status} {resp.url}"
    try:
        return resp.json()
    except Exception:
        return None

def capture_first_xhr(page: Page, pattern: str = "**/*"):
    """
    Returns a callable that, when invoked, waits for and returns first matching response.
    Useful if you want to wire it before the UI action.
    """
    return page.expect_response(pattern)
