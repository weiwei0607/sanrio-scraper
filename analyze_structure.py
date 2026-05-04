import requests
from bs4 import BeautifulSoup
import os

os.makedirs("html_dump", exist_ok=True)

years = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "ja-JP,ja;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
}

for year in years:
    url = f"https://www.sanrio.co.jp/special/characterranking/{year}/result/"
    try:
        resp = requests.get(url, headers=headers, timeout=30)
        print(f"{year}: status={resp.status_code}, len={len(resp.text)}")
        with open(f"html_dump/{year}_result.html", "w", encoding="utf-8") as f:
            f.write(resp.text)
    except Exception as e:
        print(f"{year}: ERROR {e}")

# Also try root page for years that might not have /result/
for year in [2015, 2016]:
    url = f"https://www.sanrio.co.jp/special/characterranking/{year}/"
    try:
        resp = requests.get(url, headers=headers, timeout=30)
        print(f"{year} root: status={resp.status_code}, len={len(resp.text)}")
        with open(f"html_dump/{year}_root.html", "w", encoding="utf-8") as f:
            f.write(resp.text)
    except Exception as e:
        print(f"{year} root: ERROR {e}")
