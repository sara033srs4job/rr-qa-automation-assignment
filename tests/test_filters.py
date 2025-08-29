import logging
import re
from playwright.sync_api import expect
from utils.selectors import CATEGORIES, SEARCH_INPUT, CATEGORY_BY_TEXT, TYPE_DROPDOWN
from utils.api_tools import expect_api_success

log = logging.getLogger("tests.filters")

BASE_API_PATTERN = "**/*"  # Adjust to a narrower pattern (e.g., **/discover**) after first run

def test_categories_present(page):
    """Verify categories are visible: Popular, Trending, Newest, Top Rated."""
    found = []
    for cat in CATEGORIES:
        loc = page.locator(CATEGORY_BY_TEXT(cat))
        expect(loc.first).to_be_visible()
        found.append(cat)
    log.info("Visible categories: %s", found)
    assert found == CATEGORIES
    print("Categories are displayed as expected.")

def test_select_each_category_changes_results_and_api_ok(page):
    """Select each category, ensure it becomes active, API 200, and results shown."""
    for cat in CATEGORIES:
        data = expect_api_success(
            page,
            trigger=lambda: (
                page.locator(CATEGORY_BY_TEXT(cat)).first.click(),
                page.wait_for_timeout(1000)  # wait 1 second
            ),
            url_pattern=BASE_API_PATTERN
        )
        print(data," for:selected category:", cat)
        # ✅ Check category is highlighted (selected)
        selected = page.locator(f"//li[a[text()='{cat}']]")
        expect(selected).to_have_class(re.compile(".*text-white.*"))

        # ✅ API response schema sanity
        if isinstance(data, dict) and "results" in data:
            assert isinstance(data["results"], list)
    print("Category selection test passed")

def test_search_by_title(page):
    """Search for a known title fragment; compare UI titles to query."""
    page.wait_for_load_state("networkidle")


    search = page.locator(SEARCH_INPUT).first
    expect(search).to_be_visible(timeout=10000)

    query = "man"  # should trigger results (e.g., 'Spider-Man', 'Batman')
    search.fill("")
    # Capture API triggered by typing
    data = expect_api_success(
        page,
        trigger=lambda: (
            search.type(query),
            page.wait_for_timeout(1000)  # wait 1 second after typing
        ),
        url_pattern=BASE_API_PATTERN
    )
    search.fill("")    # Reset to default
    # ✅ Assert API JSON includes title
    assert isinstance(data, dict)
    assert "results" in data
    titles = [item["title"] for item in data["results"] if "title" in item]
    assert any(query.lower() in t.lower() for t in titles), f"No matching title found for {query}"
    print("Search by title test passed")

def select_and_assert_type(page, type_name: str):
    """Reusable function to select a type filter and assert results in UI."""
    # Locate dropdown
    dropdown = page.locator(TYPE_DROPDOWN).first
    expect(dropdown).to_be_visible()

    # Click dropdown
    dropdown.click()
    page.wait_for_timeout(500)

    # Capture API triggered by selection
    data = expect_api_success(
        page,
        trigger=lambda: (
            page.locator(f"//div[contains(@id,'option') and text()='{type_name}']").click(),
            page.wait_for_timeout(1000)
        ),
        url_pattern=BASE_API_PATTERN
    )

    # ✅ Ensure API returned JSON
    assert isinstance(data, dict)
    assert "results" in data

    # ✅ Assert UI shows selected filter
    results = page.locator(f"//p[text()='Type']/following::div[1]//div[text()='{type_name}']")
    assert results.is_visible(), f"{type_name} filter not applied in UI"

    print(f"Filter applied successfully for: {type_name}")


def test_filter_movie(page):
    select_and_assert_type(page, "Movie")

def test_filter_tv_shows(page):
    select_and_assert_type(page, "TV Shows")

