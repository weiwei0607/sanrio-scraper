#!/usr/bin/env python3
import csv
import re

# 日文名 → 中文名映射
NAME_MAP = {
    "JOCHUM": "JOCHUM",
    "KIRIMIちゃん.": "KIRIMI醬",
    "SHOW BY ROCK!!": "SHOW BY ROCK!!",
    "YOSHIKITTY": "Yoshikitty",
    "yoshikitty": "Yoshikitty",
    "あひるのペックル": "貝克鴨",
    "かぶきにゃんたろう": "歌舞伎喵太郎",
    "がおぱわるぅ": "小恐龍嗚嗚",
    "ぐでたま": "蛋黃哥",
    "けろけろけろっぴ": "大眼蛙",
    "こぎみゅん": "小麥粉精靈",
    "はなまるおばけ": "花丸鬼",
    "ぼんぼんりぼん": "蹦蹦兔",
    "ぽっきょくてん": "北極企鵝",
    "まるもふびより": "毛毯熊",
    "まるもふびより(モップ)": "毛毯熊莫普",
    "まるもふびより（モップ）": "毛毯熊莫普",
    "みんなのたあ坊": "大寶",
    "アグレッシブ烈子": "衝吧烈子",
    "ウィッシュミー メル": "許願兔",
    "ウィッシュミーメル": "許願兔",
    "ウサハナ": "花小兔",
    "カリバディクス（がおっきー）": "卡利巴迪克斯",
    "クリティクリスタ": "搖滾水晶",
    "クロミ": "酷洛米",
    "コロコロクリリン": "可樂鈴",
    "シナモロール": "大耳狗",
    "シュガーバニーズ": "蜜糖邦尼",
    "シンガンクリムゾンズ": "深紅暴徒",
    "ジュエルペット": "寶石寵物",
    "タキシードサム": "山姆企鵝",
    "ターフィー": "達菲",
    "チアリーチャム": "芭蕾兔",
    "チャーミーキティ": "俏咪",
    "ディアダニエル": "丹尼爾",
    "トライクロニカ": "獨立樂團",
    "ニャ ニィ ニュ ニェ ニョン": "新幹線貓咪",
    "ニャニィニュニェニョン": "新幹線貓咪",
    "ハミングミント": "薄荷兔",
    "ハローキティ": "Hello Kitty",
    "ハローミミィ": "咪咪兔",
    "ハンギョドン": "半魚人",
    "バッドばつ丸": "酷企鵝",
    "プラズマジカ": "Plasmagica",
    "ポチャッコ": "帕恰狗",
    "ポムポムプリン": "布丁狗",
    "マイ スウィート ピアノ": "我的甜鋼琴",
    "マイスウィートピアノ": "我的甜鋼琴",
    "マイメロディ": "美樂蒂",
    "マロンクリーム": "茉莉兔",
    "ミュークルドリーミー(みゅー)": "甜夢貓",
    "ミュークルドリーミー（みゅー）": "甜夢貓",
    "リトルツインスターズ": "雙星仙子",
    "リトルフォレストフェロォ": "小森林精靈",
    "リトルフォレストフェロォ(めろぉ)": "小森林精靈(美樂)",
    "リトルフォレストフェロォ（めろぉ）": "小森林精靈(美樂)",
    "リルリルフェアリル": "莉露莉露妖精",
    "ルロロマニック": "羅曼史",
    "徒然なる操り霧幻庵": "徒然操縱霧幻庵",
}


def normalize(name):
    """规范化名字用于匹配（去空格、统一大小写、统一括号）"""
    n = name.strip()
    n = n.lower()
    n = re.sub(r'\s+', '', n)
    n = n.replace('（', '(').replace('）', ')')
    return n


# 构建规范化后的映射
NORM_MAP = {normalize(k): v for k, v in NAME_MAP.items()}

# 读取并处理 CSV
rows = []
with open('sanrio_ranking.csv', 'r', encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)
    fieldnames = ['year', 'rank', 'name_jp', 'name_zh', 'votes']
    for row in reader:
        jp_name = row['name_jp']
        zh_name = NORM_MAP.get(normalize(jp_name), '')
        if not zh_name:
            print(f"警告：未找到中文名映射：{jp_name}")
        rows.append({
            'year': row['year'],
            'rank': row['rank'],
            'name_jp': jp_name,
            'name_zh': zh_name,
            'votes': row['votes'],
        })

# 写入新 CSV
with open('sanrio_ranking.csv', 'w', encoding='utf-8-sig', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"已更新 sanrio_ranking.csv，共 {len(rows)} 筆資料")
