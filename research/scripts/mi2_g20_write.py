import json, sys
BASE = "/tmp/claude-0/s/701532693709/scratchpad"
recs = {}
with open(f"{BASE}/mi2_in/g20.jsonl", encoding="utf-8") as f:
    for line in f:
        r = json.loads(line)
        recs[r["id"]] = r

rows = [
    {"id": "M0725", "target": "世紀民生科技股份有限公司", "relation": "joint_venture_partner",
     "status": "completed_or_decided",
     "quote": "本次公開收購人為世紀民生科技股份有限公司和斐成開發科技股份有限公司"},
    {"id": "M0366", "target": "補丁公司", "relation": "contract_counterparty",
     "status": "completed_or_decided",
     "quote": "本公司與補丁公司進行策略合作開發客製化超高頻寬記憶體"},
    {"id": "M1334", "target": "榮鼎綠能股份有限公司", "relation": "investee",
     "status": "completed_or_decided",
     "quote": "取得榮鼎綠能股份有限公司股權"},
    {"id": "M1334", "target": "中鼎工程股份有限公司", "relation": "share_seller",
     "status": "completed_or_decided",
     "quote": "擬向本公司之母公司中鼎工程股份有限公司取得關聯企業榮鼎綠能股份有限公司之股權"},
]

ok = []
seen = set()
for row in rows:
    r = recs[row["id"]]
    key = (row["id"], row["target"], row["relation"])
    if key in seen:
        print("DUP", key); continue
    already = [a.split(" (")[0] for a in r["already"]]
    if row["target"] in already:
        print("ALREADY", key); continue
    q = row["quote"]
    if len(q) > 200:
        print("TOO LONG", key); continue
    if row["target"] not in q:
        print("TARGET NOT IN QUOTE", key); continue
    src = r["text"] + "\n" + r["title"]
    if q not in src:
        print("QUOTE NOT IN TEXT/TITLE", key); continue
    seen.add(key)
    ok.append(row)

out = f"{BASE}/mi2_out/g20.jsonl"
with open(out, "w", encoding="utf-8") as f:
    for row in ok:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
print("written", len(ok), "rows to", out)
