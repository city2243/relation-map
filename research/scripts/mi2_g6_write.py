import json, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
src = {}
recs = {}
for line in open(f"{BASE}/mi2_in/g6.jsonl", encoding="utf-8"):
    r = json.loads(line)
    recs[r["id"]] = r

Q_SELLERS = "Chuang's China Capital Limited; Grand Bond Investments Limited; Victory Success Investment Holding Limited;Glory Bliss Holding Limited"
Q_SUBS = "本交易證券：聯守有限公司、亞麥有限公司、聯欣鋼鐵有限公司及聯宏礦業有限公司"

rows = [
    # M0202 台達電: later-part seller list, corporate sellers not yet listed
    ("M0202", "Chuang's China Capital Limited", "share_seller", "completed_or_decided", Q_SELLERS),
    ("M0202", "Grand Bond Investments Limited", "share_seller", "completed_or_decided", Q_SELLERS),
    ("M0202", "Victory Success Investment Holding Limited", "share_seller", "completed_or_decided", Q_SELLERS),
    ("M0202", "Glory Bliss Holding Limited", "share_seller", "completed_or_decided", Q_SELLERS),
    # M1450 宏羚: historical sales-agency/distribution relationship, ended
    ("M1450", "佳能國際公司", "contract_counterparty", "terminated",
     "本公司銷貨代理經銷之產品予佳能國際公司之收入金額為71,050仟元"),
    # M0666 拍檔: simple merger with named entity (no 100% statement in record)
    ("M0666", "美麗科技股份有限公司", "merger_party", "completed_or_decided",
     "代子公司星益欣數位服務公司與美麗科技股份有限公司公告董事會決議通過簡易合併案"),
    # M1530 東生華: additional investee named in later part
    ("M1530", "高峰藥品材料(股)公司", "investee", "completed_or_decided",
     "本次交易金額包含以新台幣257,121,400元取得高峰藥品材料(股)公司普通股"),
    # M1599 燁聯: additional disposed subsidiaries listed in later part
    ("M1599", "亞麥有限公司", "divested", "proposed", Q_SUBS),
    ("M1599", "聯欣鋼鐵有限公司", "divested", "proposed", Q_SUBS),
    ("M1599", "聯宏礦業有限公司", "divested", "proposed", Q_SUBS),
]

out = []
seen = set()
errors = []
for rid, target, relation, status, quote in rows:
    r = recs[rid]
    key = (rid, target, relation)
    if key in seen:
        errors.append(("dup", key)); continue
    seen.add(key)
    if target not in quote:
        errors.append(("target_not_in_quote", key)); continue
    if len(quote) > 200:
        errors.append(("quote_too_long", key)); continue
    if not (quote in r["text"] or quote in r["title"]):
        errors.append(("quote_not_substring", key)); continue
    if any(a.startswith(target + " (" + relation + ")") for a in r["already"]):
        errors.append(("already", key)); continue
    out.append({"id": rid, "target": target, "relation": relation, "status": status, "quote": quote})

for e in errors:
    print("DROPPED", e)
with open(f"{BASE}/mi2_out/g6.jsonl", "w", encoding="utf-8") as f:
    for o in out:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
print("input records:", len(recs), "rows written:", len(out), "records with rows:", len({o["id"] for o in out}))
