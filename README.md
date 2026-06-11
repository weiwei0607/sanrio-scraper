# Sanrio Scraper

三麗鷗角色資料抓取與整理工具（Playwright + Python）。

## 主要腳本

- `scrape_sanrio.py` — 主爬蟲，抓取三麗鷗角色資料
- `fetch_pw.py` / `fetch_old_pw*.py` / `fetch_2016_pw.py` / `fetch_2019_pw.py` — 各年度人氣投票結果抓取
- `add_chinese_names.py` — 日文名 → 中文名對照補齊
- `analyze_structure.py` — 分析頁面結構
- `test_playwright.py` — Playwright 環境測試

## 使用

```bash
pip install playwright
playwright install
python3 scrape_sanrio.py
```
