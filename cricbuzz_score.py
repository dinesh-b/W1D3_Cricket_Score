from playwright.sync_api import sync_playwright
from pathlib import Path

#CSS Class Selector for the score element on the Cricbuzz website
score_selector = ".bg-white.px-4.pb-2"
#score_selector = "body > div.bg-cbLightGrayish.dark\:bg-cbBkgDark.wb\:max-w-5xl.wb\:mx-auto.wb\:mt-2.wb\:mb-40.page-wrapper > main > div.wb\:h-\[304px\].my-2 > div.carousal-list.w-full.relative.overflow-scroll.cbNoScrollbar.wb\:overflow-hidden > div > div:nth-child(1) > div > div > div > a > div.bg-white.px-4.pb-2 > div > div:nth-child(1) > span"

#score_selector = "a.flex.flex-col.gap-1.my-2"




with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(viewport={"width": 1366, "height": 768})
    page.goto("https://www.cricbuzz.com", wait_until="domcontentloaded")    
    page.wait_for_selector(score_selector, timeout=15000)
    number_of_elements = page.locator(score_selector).count()
    print(f"Number of elements found: {number_of_elements}")
    #score = page.locator(score_selector).nth(1).inner_text()
    score = page.locator(score_selector).first.inner_text()
    print(score)

    page.screenshot(path="score.png")   

    browser.close()