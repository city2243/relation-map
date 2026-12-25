import json, os

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN = os.path.join(BASE, "mi2_in", "g4.jsonl")
OUT_DIR = os.path.join(BASE, "mi2_out")
OUT = os.path.join(OUT_DIR, "g4.jsonl")

# Judgement rows (made by reading). Each: (id, target, relation, status, quote)
ROWS = []
rec_id = "M0662"
holdings = [
    ("力能能源科技(股)公司", "力能能源科技(股)公司8,000,000 股 持股100%"),
    ("天方電力(股)公司", "天方電力(股)公司 21,000,000 股 持股100%"),
    ("星伊能源(股)公司", "星伊能源(股)公司 655,000 股 持股100%"),
    ("聖二能源(股)公司", "聖二能源(股)公司 155,000 股 持股100%"),
    ("多山能源科技(股)公司", "多山能源科技(股)公司 155,000 股 持股100%"),
    ("韋世能源(股)公司", "韋世能源(股)公司 155,000 股 持股100%"),
    ("和陸能源(股)公司", "和陸能源(股)公司 150,000 股 持股100%"),
    ("德霸能源(股)公司", "德霸能源(股)公司 4,050,000 股 持股100%"),
    ("如玖能源(股)公司", "如玖能源(股)公司 50,000 股 持股100%"),
    ("詮實能源(股)公司", "詮實能源(股)公司 50,000 股 持股100%"),
    ("昇方農業(股)公司", "昇方農業(股)公司 1,800,000 股 持股100%"),
    ("三立方農業(股)公司", "三立方農業(股)公司 400,000股 持股80%"),
    ("地圓農品(股)公司", "地圓農品(股)公司 50,000 股 持股100%"),
]
for target, quote in holdings:
    ROWS.append((rec_id, target, "investee", "completed_or_decided", quote))

# Validate against input
recs = {}
with open(IN, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line:
            r = json.loads(line)
            recs[r["id"]] = r

out_rows = []
seen = set()
dropped = []
for rid, target, rel, status, quote in ROWS:
    r = recs.get(rid)
    if r is None:
        dropped.append((rid, target, "no record"))
        continue
    key = (rid, target, rel)
    if key in seen:
        dropped.append((rid, target, "duplicate"))
        continue
    if target in r.get("already", []) or any(a.startswith(target + " (") for a in r.get("already", [])):
        dropped.append((rid, target, "already listed"))
        continue
    if target not in quote:
        dropped.append((rid, target, "target not in quote"))
        continue
    if len(quote) > 200:
        dropped.append((rid, target, "quote too long"))
        continue
    if not (quote in r["text"] or quote in r["title"]):
        dropped.append((rid, target, "quote not substring of text/title"))
        continue
    seen.add(key)
    out_rows.append({"id": rid, "target": target, "relation": rel,
                     "status": status, "quote": quote})

os.makedirs(OUT_DIR, exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    for row in out_rows:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

print("input records:", len(recs))
print("rows written:", len(out_rows))
print("records with rows:", len({r["id"] for r in out_rows}))
print("records with zero rows:", len(recs) - len({r["id"] for r in out_rows}))
print("dropped:", dropped)
