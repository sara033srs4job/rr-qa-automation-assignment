import logging
from playwright.sync_api import expect

log = logging.getLogger("tests.pagination")

BASE_API_PATTERN = "**/*"  # Narrow once you see the real endpoint, e.g., **/discover*page=*

def go_to_page(page, page_number: int):
    # Pagination button for requested page
    button = page.locator(f"//a[@role='button' and @aria-label='Page {page_number}']")
    button.scroll_into_view_if_needed()
    button.wait_for(state="visible")
    button.click()

    # Wait for that page to become active
    expect(
        page.locator(f"//a[@role='button' and @aria-label='Page {page_number} is your current page']")
    ).to_be_visible(timeout=5000)

def go_to_page_and_verify_content(page, page_number: int):
    items = page.locator("//div[@class='flex flex-col items-center']//p")  # replace with actual result element
    old_first = items.first.inner_text()

    go_to_page(page, page_number)
    page.wait_for_timeout(1000)  # allow UI update

    new_first = items.first.inner_text()
    print("Previous page data: ",old_first," New page data: ", new_first)
    assert old_first != new_first, f"Page {page_number} did not update content"

def test_next_pagination(page):
    BASE_API_PATTERN = "/api/search"   # adjust to your API endpoint

    # Get page 2 data
    page2_data = go_to_page_and_verify_content(page, 2)

    # ✅ Verify that "Page 2" button is active
    page.locator("//a[@role='button' and @aria-label='Page 2 is your current page']").wait_for()

def test_previous_pagination(page):
    BASE_API_PATTERN = "/api/search"   # adjust to your API endpoint

    # Get page 1 data
    page2_data = go_to_page_and_verify_content(page, 1)

    # ✅ Verify that "Page 1" button is active
    page.locator("//a[@role='button' and @aria-label='Page 1 is your current page']").wait_for()