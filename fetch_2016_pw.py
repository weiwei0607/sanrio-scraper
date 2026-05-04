from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    url = "https://www.sanrio.co.jp/special/characterranking/2016/result/news/chracterRanking.html"
    page.goto(url, wait_until="networkidle", timeout=30000)
    page.wait_for_timeout(3000)
    html = page.content()
    with open("html_dump/2016_news_pw.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Saved, length={len(html)}, has_purin={'ポムポムプリン' in html}, has_vote={'票' in html}")
    browser.close()
