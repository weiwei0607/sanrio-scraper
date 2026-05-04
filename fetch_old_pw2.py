from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    for year in [2015, 2016]:
        url = f"https://www.sanrio.co.jp/special/characterranking/{year}/result/"
        page.goto(url, wait_until="networkidle", timeout=30000)
        page.wait_for_timeout(3000)
        html = page.content()
        with open(f"html_dump/{year}_pw.html", "w", encoding="utf-8") as f:
            f.write(html)
        print(f"Saved {year}")
    
    browser.close()
