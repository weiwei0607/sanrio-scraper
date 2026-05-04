from playwright.sync_api import sync_playwright

urls = [
    "https://www.sanrio.co.jp/special/characterranking/2024/result/",
    "https://www.sanrio.co.jp/special/characterranking/2022/result/",
    "https://www.sanrio.co.jp/special/characterranking/2017/result/",
]

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    
    for url in urls:
        print(f"Fetching {url}")
        try:
            page.goto(url, wait_until="networkidle", timeout=30000)
            # wait a bit for JS to render
            page.wait_for_timeout(3000)
            html = page.content()
            print(f"  Loaded, length={len(html)}")
            # check for vote data
            if "票" in html:
                print(f"  Contains '票'")
            if "シナモロール" in html:
                print(f"  Contains シナモロール")
        except Exception as e:
            print(f"  Error: {e}")
    
    browser.close()
