from playwright.sync_api import sync_playwright
from pathlib import Path

MATCH_DETAILS = "aus-vs-nz-1st-test-new-zealand-tour-of-australia-2026-27"
DEBUG_FILE = Path(r"D:\Dinesh\Learn\Projects\GENAI PROGRAM\cricket-score\debug_aus_nz.txt")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(viewport={"width": 1366, "height": 768})
    page.goto("https://www.cricbuzz.com", wait_until="domcontentloaded")

    page.screenshot(path="score.png")
    browser.close()