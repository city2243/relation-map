import json, sys
IN = "/tmp/claude-0/s/701532693709/scratchpad/mi2_in/g8.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi2_out/g8.jsonl"

rows = [
 {"id": "M1015", "target": "和信立化學工業股份有限公司", "relation": "joint_venture_partner", "status": "proposed",
  "quote": "本次公開收購人為世紀民生科技股份有限公司和信立化學工業股份有限公司"},
 {"id": "M0447", "target": "Green Siam Company Limited", "relation": "share_seller", "status": "completed_or_decided",
  "quote": "另於2017/12/31向Green Siam Company Limited以USD 769,177.78取得Evergreen Shipping Agency (Thailand) Co., Ltd. 34%股權"},
 {"id": "M0447", "target": "Evergreen International S.A.", "relation": "share_seller", "status": "completed_or_decided",
  "quote": "Peony Investment S.A.於2007/12/31向Evergreen International S.A.以USD 1,236,222.03取得Evergreen Shipping Agency (Thailand) Co., Ltd. 25.5%股權"},
]

recs = {}
with open(IN, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line:
            r = json.loads(line)
            recs[r["id"]] = r

seen = set()
out = []
bad = 0
for row in rows:
    r = recs.get(row["id"])
    if r is None:
        print("missing id", row["id"]); bad += 1; continue
    src = (r.get("title") or "") + "\n" + (r.get("text") or "")
    q = row["quote"]
    ok = (q in src) and (len(q) <= 200) and (row["target"] in q)
    key = (row["id"], row["target"], row["relation"])
    if key in seen:
        ok = False
    if not ok:
        print("FAIL", row["id"], row["target"]); bad += 1; continue
    seen.add(key)
    out.append({"id": row["id"], "target": row["target"], "relation": row["relation"], "status": row["status"], "quote": q})

with open(OUT, "w", encoding="utf-8") as f:
    for o in out:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
print("written", len(out), "failures", bad)
