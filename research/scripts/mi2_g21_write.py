import json, os, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN = os.path.join(BASE, "mi2_in", "g21.jsonl")
OUT_DIR = os.path.join(BASE, "mi2_out")
OUT = os.path.join(OUT_DIR, "g21.jsonl")

RELATIONS = {"investee", "divested", "share_seller", "share_buyer", "acquirer_of",
             "acquired_by", "merger_party", "joint_venture_partner",
             "contract_counterparty", "litigation_counterparty"}
STATUSES = {"completed_or_decided", "proposed", "terminated", "unknown"}

# Judgement-based rows (targets read by hand from the later part of each record).
ROWS = [
    {
        "id": "M0724",
        "target": "世紀民生科技股份有限公司",
        "relation": "joint_venture_partner",
        "status": "proposed",
        "quote": "本次公開收購人為世紀民生科技股份有限公司和斐成開發科技股份有限公司，分別收購數量為10,440,000股及3,132,000股",
    },
    {
        "id": "M0263",
        "target": "宏葉新技股份有限公司",
        "relation": "investee",
        "status": "proposed",
        "quote": "本公司向華元科技控股有限公司收購宏葉新技股份有限公司約99.97%股權",
    },
]

records = {}
with open(IN, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        records[r["id"]] = r

seen = set()
valid = []
for row in ROWS:
    rec = records.get(row["id"])
    if rec is None:
        print("DROP no record", row["id"]); continue
    key = (row["id"], row["target"], row["relation"])
    if key in seen:
        print("DROP duplicate", key); continue
    if row["relation"] not in RELATIONS or row["status"] not in STATUSES:
        print("DROP bad enum", key); continue
    already = {a.split(" (")[0] for a in rec.get("already", [])}
    if row["target"] in already:
        print("DROP already listed", key); continue
    q = row["quote"]
    if len(q) > 200:
        print("DROP quote too long", key); continue
    if row["target"] not in q:
        print("DROP target not in quote", key); continue
    if q not in rec["text"] and q not in rec["title"]:
        print("DROP quote not substring of text/title", key); continue
    seen.add(key)
    valid.append(row)

os.makedirs(OUT_DIR, exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    for row in valid:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

print("input records:", len(records))
print("rows written:", len(valid))
print("records with rows:", sorted({r["id"] for r in valid}))
print("records with zero rows:", len(records) - len({r["id"] for r in valid}))
