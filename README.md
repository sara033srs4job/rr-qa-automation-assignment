Running Tests

Install dependencies:
pip install -r requirements.txt
python -m playwright install

Run all tests:
pytest
Run tests in specific file:
pytest tests/test_pagination.py
Run specific test:
pytest -k "test_search_by_title" -v

## Step-by-Step Test Descriptions (creative & human-readable)
1. **Categories sanity**
   - Open Discover → Confirm the 4 categories are visible: *Popular, Trending, Newest, Top Rated*.
   - Click each category → Expect a successful API call and refreshed result cards.
2. **Title search**
   - Focus the Search input → Enter a fragment (e.g., `"man"`).
   - Submit → Expect 2xx API and at least one title containing `"man"` in UI.
3. **Type filter**
   - Type drop down selected and expect successful selection path updated
4. **Genre filter*
   - Genre selected ,only movie with genre_ids contains selected id should expect to display
5. **Pagination**
   - Click **Next** → First the movie name should differ from page 1; 
   - Click **Previous** → Return to original results.


## Framework & Libraries
- **Language**: Python 3.x
- **Runner**: `pytest`
- **Automation**: `playwright` (Chromium)
- **Reports**: `pytest-html` (console + `report.html`)
- **Logging**: Python `logging` to `logs/test_run.log`
- **Artifacts**: Screenshots auto-attached to `report.html` on failures