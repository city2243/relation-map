import json, sys
base = "/tmp/claude-0/s/701532693709/scratchpad"
inp = f"{base}/mi2_in/g10.jsonl"
out = f"{base}/mi2_out/g10.jsonl"

rows = [
    {"id": "M1013", "target": "上曜建設開發股份有限公司", "relation": "joint_venture_partner",
     "status": "completed_or_decided",
     "quote": "本次公開收購人為上曜建設開發股份有限公司和世紀民生科技股份有限公司"},
    {"id": "M1582", "target": "百和興業股份有限公司", "relation": "investee",
     "status": "completed_or_decided",
     "quote": "應募百和興業股份有限公司現金增資案"},
]

recs = {}
n_in = 0
with open(inp, encoding="utf-8") as f:
    for line in f:
        if line.strip():
            n_in += 1
            r = json.loads(line)
            recs[r["id"]] = r

valid = []
seen = set()
for row in rows:
    r = recs.get(row["id"])
    if r is None:
        print("DROP no record", row["id"]); continue
    q = row["quote"]
    ok_src = (q in (r.get("text") or "")) or (q in (r.get("title") or ""))
    ok_tgt = row["target"] in q
    ok_len = len(q) <= 200
    ok_new = not any(a.startswith(row["target"]) and False for a in [])
    key = (row["id"], row["target"], row["relation"])
    if not (ok_src and ok_tgt and ok_len) or key in seen:
        print("DROP", key, ok_src, ok_tgt, ok_len); continue
    seen.add(key)
    valid.append(row)

with open(out, "w", encoding="utf-8") as f:
    for row in valid:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
print("input records:", n_in, "rows written:", len(valid))
