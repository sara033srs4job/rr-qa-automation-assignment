# Central place to adjust selectors if the demo site changes

CATEGORIES = ["Popular", "Trend", "Newest", "Top rated"]

# Visible controls
SEARCH_INPUT = "//input[contains(@placeholder, \"SEARCH\")]"
CATEGORY_BY_TEXT = lambda name: f"xpath=//li/a[normalize-space(text())='{name}']"

#Discover Options
TYPE_DROPDOWN = "//p[text()='Type']/following::div[1]"
