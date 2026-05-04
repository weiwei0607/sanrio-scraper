from playwright.sync_api import sync_playwright
import os

os.makedirs("html_dump", exist_ok=True)

years = [2022, 2024]

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    for year in years:
        url = f"https://www.sanrio.co.jp/special/characterranking/{year}/result/"
        print(f"Fetching {year}")
        try:
            page.goto(url, wait_until="networkidle", timeout=30000)
            page.wait_for_timeout(3000)
            html = page.content()
            with open(f"html_dump/{year}_pw.html", "w", encoding="utf-8") as f:
                f.write(html)
            print(f"  Saved, length={len(html)}")
        except Exception as e:
            print(f"  Error: {e}")
    
    browser.close()
