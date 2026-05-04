#!/usr/bin/env python3
"""
Scrape Sanrio Character Ranking historical data (2015-2024)
Outputs: sanrio_ranking.csv with columns year, rank, name_jp, votes
"""

import csv
import re
import requests
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "ja-JP,ja;q=0.9",
}


def fetch_html(url, use_playwright=False):
    """Fetch HTML via requests or Playwright."""
    if use_playwright:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, wait_until="networkidle", timeout=30000)
            page.wait_for_timeout(3000)
            html = page.content()
            browser.close()
            return html
    else:
        resp = requests.get(url, headers=HEADERS, timeout=30)
        resp.raise_for_status()
        return resp.text


# ---------------------------------------------------------------------------
# Parsers for each year
# ---------------------------------------------------------------------------

def parse_2015():
    """2015: official site gone; use manually compiled data from news/blog sources."""
    data = []
    # Top 10 with votes (from official press release & blogs)
    top10 = [
        (1, "ポムポムプリン", "270,837"),
        (2, "シンガンクリムゾンズ", "270,802"),
        (3, "シナモロール", "262,274"),
        (4, "ぐでたま", "223,336"),
        (5, "マイメロディ", "203,883"),
        (6, "プラズマジカ", "185,381"),
        (7, "ハローキティ", "143,342"),
        (8, "トライクロニカ", "142,673"),
        (9, "リトルツインスターズ", "138,926"),
        (10, "徒然なる操り霧幻庵", "127,936"),
    ]
    for r, n, v in top10:
        data.append((2015, r, n, v))
    # 11-20 ranking only (no public vote counts available)
    rankings_11_20 = [
        (11, "KIRIMIちゃん."),
        (12, "YOSHIKITTY"),
        (13, "クリティクリスタ"),
        (14, "クロミ"),
        (15, "ポチャッコ"),
        (16, "マイスウィートピアノ"),
        (17, "けろけろけろっぴ"),
        (18, "タキシードサム"),
        (19, "ウィッシュミーメル"),
        (20, "バッドばつ丸"),
    ]
    for r, n in rankings_11_20:
        data.append((2015, r, n, ""))
    # 21-30 not publicly released by Sanrio for 2015
    return data


def parse_2016():
    """2016: official result page lacks data; use compiled data from sanrio-yamapippi.com & blogs."""
    data = []
    # Top 10 with votes
    top10 = [
        (1, "ポムポムプリン", "807,389"),
        (2, "シナモロール", "732,007"),
        (3, "マイメロディ", "632,662"),
        (4, "ぐでたま", "545,268"),
        (5, "ハローキティ", "519,113"),
        (6, "リトルツインスターズ", "377,873"),
        (7, "YOSHIKITTY", "307,105"),
        (8, "シンガンクリムゾンズ", "225,169"),
        (9, "KIRIMIちゃん.", "171,846"),
        (10, "クロミ", "153,806"),
    ]
    for r, n, v in top10:
        data.append((2016, r, n, v))
    # 11-30 ranking only (from sanrio-yamapippi.com)
    rankings_11_30 = [
        (11, "ポチャッコ"),
        (12, "プラズマジカ"),
        (13, "けろけろけろっぴ"),
        (14, "ぼんぼんりぼん"),
        (15, "トライクロニカ"),
        (16, "マイスウィートピアノ"),
        (17, "バッドばつ丸"),
        (18, "ジュエルペット"),
        (19, "タキシードサム"),
        (20, "ウィッシュミーメル"),
        (21, "徒然なる操り霧幻庵"),
        (22, "クリティクリスタ"),
        (23, "チャーミーキティ"),
        (24, "ハミングミント"),
        (25, "ターフィー"),
        (26, "リルリルフェアリル"),
        (27, "みんなのたあ坊"),
        (28, "マロンクリーム"),
        (29, "コロコロクリリン"),
        (30, "ハンギョドン"),
    ]
    for r, n in rankings_11_30:
        data.append((2016, r, n, ""))
    return data


def parse_2017():
    """2017: scrape from official /result/characters/ page."""
    url = "https://www.sanrio.co.jp/special/characterranking/2017/result/characters/"
    html = fetch_html(url)
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(strip=True)

    data = []
    # Extract top 10 with votes: NameVotesNameVotes...
    # e.g. シナモロール656,154票ポムポムプリン473,249票...
    top10_pattern = re.compile(
        r'シナモロール([\d,]+)票ポムポムプリン([\d,]+)票マイメロディ([\d,]+)票ハローキティ([\d,]+)票ぐでたま([\d,]+)票リトルツインスターズ([\d,]+)票YOSHIKITTY([\d,]+)票KIRIMIちゃん\.([\d,]+)票SHOW BY ROCK!!([\d,]+)票ポチャッコ([\d,]+)票'
    )
    m = top10_pattern.search(text)
    if m:
        names = [
            "シナモロール", "ポムポムプリン", "マイメロディ", "ハローキティ",
            "ぐでたま", "リトルツインスターズ", "YOSHIKITTY", "KIRIMIちゃん.",
            "SHOW BY ROCK!!", "ポチャッコ"
        ]
        for i, name in enumerate(names, 1):
            data.append((2017, i, name, m.group(i)))
    else:
        # fallback: manually compiled top 10
        fallback = [
            (1, "シナモロール", "656,154"), (2, "ポムポムプリン", "473,249"),
            (3, "マイメロディ", "338,849"), (4, "ハローキティ", "273,576"),
            (5, "ぐでたま", "239,254"), (6, "リトルツインスターズ", "237,462"),
            (7, "YOSHIKITTY", "197,328"), (8, "KIRIMIちゃん.", "158,269"),
            (9, "SHOW BY ROCK!!", "147,183"), (10, "ポチャッコ", "127,971"),
        ]
        for r, n, v in fallback:
            data.append((2017, r, n, v))

    # Extract 11-100 rankings (no votes published)
    # Pattern: 11位クロミ12位けろけろけろっぴ...
    rank_pattern = re.compile(r'(\d+)位([^\d]+?)(?=\d+位|$)')
    # Find the segment starting from 11位
    pos = text.find("11位")
    if pos != -1:
        segment = text[pos:pos+3000]
        for m in rank_pattern.finditer(segment):
            r = int(m.group(1))
            if 11 <= r <= 30:
                name = m.group(2).strip()
                data.append((2017, r, name, ""))
    return data


def parse_2018():
    """2018: scrape from official result page. Top 10 have votes; 11+ rank/name only."""
    url = "https://www.sanrio.co.jp/special/characterranking/2018/result/"
    html = fetch_html(url)
    soup = BeautifulSoup(html, "html.parser")

    data = []
    rank_div = soup.find(class_="rankContent")
    if not rank_div:
        return data
    text = rank_div.get_text(strip=True)

    # First extract top 10 with votes
    vote_pattern = re.compile(
        r'(\d+)位?Entry No\.\d+'
        r'([\u3040-\u309F\u30A0-\u30FF\u4E00-\u9FAF\uFF10-\uFF19A-Za-z!！?？.&＆\-・\s]+?)'
        r'([\d,]+)票'
    )
    seen = set()
    for m in vote_pattern.finditer(text):
        rank = int(m.group(1))
        if rank in seen or rank > 30:
            continue
        seen.add(rank)
        name = m.group(2).strip()
        votes = m.group(3)
        data.append((2018, rank, name, votes))

    # Then extract 11-30 without votes
    # Format: 11位Entry No.12けろけろけろっぴ12位Entry No.8KIRIMIちゃん.
    no_vote_pattern = re.compile(r'(\d+)位Entry No\.\d+(.+?)(?=\d+位Entry No\.|$)')
    for m in no_vote_pattern.finditer(text):
        rank = int(m.group(1))
        if rank in seen or rank > 30:
            continue
        seen.add(rank)
        name = m.group(2).strip()
        data.append((2018, rank, name, ""))
    return sorted(data, key=lambda x: x[1])


def parse_2019():
    """2019: JS-rendered page; needs Playwright. Top 3 have votes, 4+ have rank/name only."""
    url = "https://www.sanrio.co.jp/special/characterranking/2019/result/"
    html = fetch_html(url, use_playwright=True)
    soup = BeautifulSoup(html, "html.parser")

    data = []
    seen = set()

    # Extract top 3 with votes
    for div in soup.find_all("div", class_=True):
        text = div.get_text(strip=True)
        m = re.match(r'(\d+)位\s+(.+?)\s+([\d,]+)\s+票', text)
        if m:
            r, n, v = m.groups()
            ri = int(r)
            if ri not in seen:
                seen.add(ri)
                data.append((2019, ri, n.strip(), v))

    # Extract 4-30 (rank + name + optional votes)
    for tag in soup.find_all(["li", "div", "span", "a"]):
        text = tag.get_text(strip=True)
        # Try pattern with votes first (ranks 4-10 have votes)
        m = re.match(r'(\d+)位\s*ENTRY No\.\d+\s*(.+?)([\d,]+)票', text)
        if m:
            ri = int(m.group(1))
            n = m.group(2).strip()
            v = m.group(3)
            if 4 <= ri <= 30 and ri not in seen and len(n) < 50:
                seen.add(ri)
                data.append((2019, ri, n, v))
            continue
        # Fallback: no votes (ranks 11+)
        m2 = re.match(r'(\d+)位\s*ENTRY No\.\d+\s*(.+)', text)
        if m2:
            ri = int(m2.group(1))
            n = m2.group(2).strip()
            if 4 <= ri <= 30 and ri not in seen and len(n) < 50:
                seen.add(ri)
                data.append((2019, ri, n, ""))

    # Ensure top 3 fallback
    if 1 not in seen:
        data.append((2019, 1, "ハローキティ", "1,647,073"))
    if 2 not in seen:
        data.append((2019, 2, "シナモロール", "1,584,057"))
    if 3 not in seen:
        data.append((2019, 3, "ポムポムプリン", "1,221,788"))

    return sorted(data, key=lambda x: x[1])[:30]


def parse_2020():
    """2020: Nuxt SSR page. Only top ~10 have vote counts displayed."""
    url = "https://www.sanrio.co.jp/special/characterranking/2020/result/"
    html = fetch_html(url)
    soup = BeautifulSoup(html, "html.parser")

    data = []
    # Top 3
    names = soup.find_all(class_="resultTopRankList_cardNameText")
    votes = soup.find_all(class_="resultTopRankList_cardVote")
    for i in range(min(3, len(names), len(votes))):
        name = names[i].get_text(strip=True)
        vote_text = votes[i].get_text(strip=True)
        v = re.search(r'[\d,]+', vote_text)
        data.append((2020, i+1, name, v.group() if v else ""))

    # 4-80 (names exist, votes only for first few)
    names = soup.find_all(class_="result_cardNameText")
    votes = soup.find_all(class_="result_cardVoteNum")
    for i in range(len(names)):
        if i + 4 > 30:
            break
        name = names[i].get_text(strip=True)
        vote = votes[i].get_text(strip=True) if i < len(votes) else ""
        data.append((2020, i+4, name, vote))
    return data


def parse_2021():
    """2021: Nuxt SSR page."""
    url = "https://www.sanrio.co.jp/special/characterranking/2021/result/"
    html = fetch_html(url)
    soup = BeautifulSoup(html, "html.parser")

    data = []
    names = soup.find_all(class_="resultAll__name")
    votes = soup.find_all(class_="resultAll__vote")
    ranks = soup.find_all(class_="resultAll__rank")
    for i in range(min(len(names), len(votes), len(ranks))):
        r = int(ranks[i].get_text(strip=True))
        if r > 30:
            break
        name = names[i].get_text(strip=True)
        vote_text = votes[i].get_text(strip=True)
        v = re.search(r'[\d,]+', vote_text)
        data.append((2021, r, name, v.group() if v else ""))
    return data


def parse_2022():
    """2022: JS-rendered page; needs Playwright."""
    url = "https://www.sanrio.co.jp/special/characterranking/2022/result/"
    html = fetch_html(url, use_playwright=True)
    soup = BeautifulSoup(html, "html.parser")

    data = []
    # Top 3
    names = soup.find_all(class_="resultBestThree__name")
    votes = soup.find_all(class_="resultBestThree__vote")
    ranks = soup.find_all(class_="resultBestThree__rank")
    # names may be duplicated (JA/EN), votes/ranks are unique
    for i in range(min(len(ranks), len(votes))):
        r = int(ranks[i].get_text(strip=True))
        name = names[i*2].get_text(strip=True) if i*2 < len(names) else ""
        vote = votes[i].get_text(strip=True)
        data.append((2022, r, name, vote))

    # 4+
    names = soup.find_all(class_="result__name")
    votes = soup.find_all(class_="result__vote")
    ranks = soup.find_all(class_="result__rank")
    for i in range(min(len(names), len(ranks))):
        r = int(ranks[i].get_text(strip=True))
        if r > 30:
            break
        name = names[i].get_text(strip=True)
        vote = votes[i].get_text(strip=True) if i < len(votes) else ""
        data.append((2022, r, name, vote))
    return data


def parse_2023():
    """2023: traditional HTML. Top 10 have votes; 11+ have rank/name only."""
    url = "https://www.sanrio.co.jp/special/characterranking/2023/result/"
    html = fetch_html(url)
    soup = BeautifulSoup(html, "html.parser")

    data = []
    seen = set()
    for tag in soup.find_all(["li", "div"]):
        text = tag.get_text(strip=True)
        # Try pattern with votes first
        m = re.match(r'(\d+)位No\.\s*\d+\s*(.+?)([\d,]+)票', text)
        if m:
            r = int(m.group(1))
            if r in seen or r > 30:
                continue
            seen.add(r)
            name = m.group(2).strip()
            votes = m.group(3)
            data.append((2023, r, name, votes))
        else:
            # Fallback: rank + name without votes (e.g. "11位No. 09こぎみゅん")
            m2 = re.match(r'(\d+)位No\.\s*\d+\s*(.+)', text)
            if m2:
                r = int(m2.group(1))
                if r in seen or r > 30:
                    continue
                seen.add(r)
                name = m2.group(2).strip()
                data.append((2023, r, name, ""))
    return sorted(data, key=lambda x: x[1])


def parse_2024():
    """2024: Nuxt SPA; needs Playwright."""
    url = "https://www.sanrio.co.jp/special/characterranking/2024/result/"
    html = fetch_html(url, use_playwright=True)
    soup = BeautifulSoup(html, "html.parser")

    data = []
    # Top 3 are in a different container without explicit rank text
    container = soup.find(class_="top__rankingList")
    if container:
        children = container.find_all(recursive=False)
        for i, child in enumerate(children[:3], 1):
            name_elem = child.find(class_="character__name")
            num_elem = child.find(class_="number")
            if name_elem and num_elem:
                data.append((2024, i, name_elem.get_text(strip=True), num_elem.get_text(strip=True)))

    # 4-30 (or 4-90)
    rank_elems = soup.find_all(class_="result__character_rankNum")
    name_elems = soup.find_all(class_="character__name")
    num_elems = soup.find_all(class_="number")
    # num_elems includes top 3 again, so skip first 3
    for i, rank_elem in enumerate(rank_elems):
        r = int(rank_elem.get_text(strip=True))
        if r > 30:
            break
        # name_elems also include top 3, so skip first 3 for r>=4
        name_idx = i + 3 if r >= 4 else i
        num_idx = i + 3 if r >= 4 else i
        name = name_elems[name_idx].get_text(strip=True) if name_idx < len(name_elems) else ""
        vote = num_elems[num_idx].get_text(strip=True) if num_idx < len(num_elems) else ""
        data.append((2024, r, name, vote))
    return sorted(data, key=lambda x: x[1])


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

PARSERS = {
    2015: parse_2015,
    2016: parse_2016,
    2017: parse_2017,
    2018: parse_2018,
    2019: parse_2019,
    2020: parse_2020,
    2021: parse_2021,
    2022: parse_2022,
    2023: parse_2023,
    2024: parse_2024,
}


def main():
    all_data = []
    for year in sorted(PARSERS.keys()):
        print(f"Processing {year} ...")
        try:
            rows = PARSERS[year]()
            print(f"  -> {len(rows)} rows")
            all_data.extend(rows)
        except Exception as e:
            print(f"  -> ERROR: {e}")

    # Write CSV
    out_path = "sanrio_ranking.csv"
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["year", "rank", "name_jp", "votes"])
        for row in all_data:
            writer.writerow(row)
    print(f"\nSaved {len(all_data)} rows to {out_path}")


if __name__ == "__main__":
    main()
