import json, os

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN = os.path.join(BASE, "mi2_in", "g11.jsonl")
OUT = os.path.join(BASE, "mi2_out", "g11.jsonl")

rows = [
    {"id": "M0564", "target": "合庫投信", "relation": "merger_party", "status": "proposed",
     "quote": "代本公司之子公司兆豐投信公告董事會決議與第一金投信、合庫投信、華南永昌投信辦理合併相關事宜"},
    {"id": "M0564", "target": "華南永昌投信", "relation": "merger_party", "status": "proposed",
     "quote": "代本公司之子公司兆豐投信公告董事會決議與第一金投信、合庫投信、華南永昌投信辦理合併相關事宜"},
    {"id": "M0636", "target": "Future", "relation": "investee", "status": "completed_or_decided",
     "quote": "文曄及茂宣合資新設WT Morrihan，收購Future 100%股權"},
    {"id": "M0636", "target": "Future Electronics Inc.", "relation": "merger_party", "status": "completed_or_decided",
     "quote": "WT Morrihan Investment Limited已於加拿大時間2024年4月2日與原Future Electronics Inc. 結合合併後消滅"},
]

recs = {}
with open(IN, encoding="utf-8") as f:
    for line in f:
        r = json.loads(line)
        recs[r["id"]] = r

valid = []
seen = set()
dropped = []
for row in rows:
    r = recs.get(row["id"])
    ok = r is not None
    if ok:
        src = r["title"] + "\n" + r["text"]
        ok = (row["quote"] in r["title"] or row["quote"] in r["text"])
        ok = ok and (row["target"] in row["quote"]) and len(row["quote"]) <= 200
        already = {a.rsplit(" (", 1)[0] + "|" + a.rsplit(" (", 1)[1].rstrip(")") for a in r["already"]}
        key = (row["id"], row["target"], row["relation"])
        ok = ok and key not in seen and (row["target"] + "|" + row["relation"]) not in already
        seen.add(key)
    if ok:
        valid.append(row)
    else:
        dropped.append(row)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    for row in valid:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

print("input records:", len(recs))
print("rows written:", len(valid))
print("rows dropped:", len(dropped))
for d in dropped:
    print("DROPPED", d["id"], d["target"], d["relation"])
