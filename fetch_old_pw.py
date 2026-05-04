from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    for year in [2015, 2016, 2017]:
        url = f"https://www.sanrio.co.jp/special/characterranking/{year}/result/"
        print(f"Fetching {year}")
        try:
            page.goto(url, wait_until="networkidle", timeout=30000)
            page.wait_for_timeout(3000)
            html = page.content()
            print(f"  length={len(html)}, has_vote={'票' in html}, has_cinnamon={'シナモロール' in html}")
        except Exception as e:
            print(f"  Error: {e}")
    
    browser.close()
