import json, sys
base = "/tmp/claude-0/s/701532693709/scratchpad"
inp = {}
with open(f"{base}/mi2_in/g22.jsonl", encoding="utf-8") as f:
    for line in f:
        r = json.loads(line)
        inp[r["id"]] = r
rows = [
    {"id": "M1468", "target": "世紀民生科技股份有限公司", "relation": "joint_venture_partner", "status": "proposed",
     "quote": "本次公開收購人為星雲電腦股份有限公司和世紀民生科技股份有限公司，分別收購數量為6,115,000股及11,183,000股"},
    {"id": "M1529", "target": "高峰生物科技(股)公司", "relation": "investee", "status": "completed_or_decided",
     "quote": "以新台幣44,330,000元取得高峰生物科技(股)公司普通股"},
    {"id": "M0237", "target": "Expressive Profits Incorporated", "relation": "investee", "status": "completed_or_decided",
     "quote": "代子公司Foxconn Singapore Pte Ltd公告取得Expressive Profits Incorporated股份"},
    {"id": "M1171", "target": "congatec GmbH", "relation": "contract_counterparty", "status": "proposed",
     "quote": "加深與congatec GmbH之合作"},
]
seen = set(); ok = []; bad = []
for r in rows:
    rec = inp[r["id"]]
    key = (r["id"], r["target"], r["relation"])
    if key in seen: bad.append((r, "dup")); continue
    seen.add(key)
    q = r["quote"]
    if len(q) > 200: bad.append((r, "long")); continue
    if r["target"] not in q: bad.append((r, "target not in quote")); continue
    if not (q in rec["text"] or q in rec["title"]): bad.append((r, "quote not in text/title")); continue
    if any(t == r["target"] and rel == r["relation"] for t, rel in
           [(a.split(" (")[0], a.split(" (")[1].rstrip(")")) for a in rec["already"]]):
        bad.append((r, "already")); continue
    ok.append(r)
out = f"{base}/mi2_out/g22.jsonl"
with open(out, "w", encoding="utf-8") as f:
    for r in ok:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("written", len(ok), "rejected", bad)
print("input records", len(inp))
