from playwright.sync_api import sync_playwright
from pathlib import Path

MATCH_DETAILS = "aus-vs-nz-1st-test-new-zealand-tour-of-australia-2026-27"
DEBUG_FILE = Path(r"D:\Dinesh\Learn\Projects\GENAI PROGRAM\cricket-score\debug_aus_nz.txt")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(viewport={"width": 1366, "height": 768})
    page.goto("https://www.cricbuzz.com", wait_until="domcontentloaded")

    page.screenshot(path="score.png")

    print(page.title())
    print("Extracting match details for:", MATCH_DETAILS)
    match_selector = f"a[href*='{MATCH_DETAILS}']"
    link_element = page.wait_for_selector(match_selector, state="visible")
    

    href = link_element.get_attribute("href")
    full_url = f"https://www.cricbuzz.com{href}"

    # 2. Navigate to the match page and wait for its heading/content to render
    page.goto(full_url, wait_until="domcontentloaded")
    page.wait_for_selector("h1", state="visible", timeout=15000)

    body_text = page.inner_text("body")
    DEBUG_FILE.write_text(body_text, encoding="utf-8")
    print(f"Saved match text to: {DEBUG_FILE}")    


    browser.close()