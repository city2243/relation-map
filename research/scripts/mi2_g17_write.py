import json, os

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN = os.path.join(BASE, "mi2_in", "g17.jsonl")
OUT = os.path.join(BASE, "mi2_out", "g17.jsonl")

# Hand-judged rows (second pass: only relations not already extracted).
ROWS = [
    {
        "id": "M0766",
        "target": "山太士",
        "relation": "contract_counterparty",
        "status": "proposed",
        "quote": "辛耘擬聯合山太士與新群三方策略聯盟",
    },
    {
        "id": "M0766",
        "target": "新群",
        "relation": "contract_counterparty",
        "status": "proposed",
        "quote": "辛耘擬聯合山太士與新群三方策略聯盟",
    },
]

ENUM_REL = {"investee", "divested", "share_seller", "share_buyer", "acquirer_of",
            "acquired_by", "merger_party", "joint_venture_partner",
            "contract_counterparty", "litigation_counterparty"}
ENUM_STATUS = {"completed_or_decided", "proposed", "terminated", "unknown"}

recs = {}
with open(IN, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line:
            r = json.loads(line)
            recs[r["id"]] = r

seen = set()
out = []
for row in ROWS:
    r = recs[row["id"]]
    assert row["relation"] in ENUM_REL, row
    assert row["status"] in ENUM_STATUS, row
    assert len(row["quote"]) <= 200, row
    assert row["quote"] in r["text"] or row["quote"] in r["title"], ("quote not in text/title", row)
    assert row["target"] in row["quote"], ("target not in quote", row)
    key = (row["id"], row["target"], row["relation"])
    assert key not in seen, key
    seen.add(key)
    out.append(row)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    for row in out:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

print("input records:", len(recs), "rows written:", len(out))
