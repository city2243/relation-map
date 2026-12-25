import json, sys
IN = "/tmp/claude-0/s/701532693709/scratchpad/mi2_in/g13.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi2_out/g13.jsonl"

rows = [
    {"id": "M0201", "target": "Grand Bond Investments Limited", "relation": "share_seller",
     "status": "completed_or_decided",
     "quote": "Grand Bond Investments Limited; Victory Success Investment Holding Limited上述交易相對人非本公司之關係人"},
    {"id": "M0201", "target": "Victory Success Investment Holding Limited", "relation": "share_seller",
     "status": "completed_or_decided",
     "quote": "Grand Bond Investments Limited; Victory Success Investment Holding Limited上述交易相對人非本公司之關係人"},
    {"id": "M0172", "target": "日野自動車", "relation": "contract_counterparty",
     "status": "completed_or_decided",
     "quote": "過去一年及預計未來一年內：將持續代理、銷售日野自動車商品"},
    {"id": "M0775", "target": "磐旭", "relation": "contract_counterparty",
     "status": "completed_or_decided",
     "quote": "為增加與磐旭之策略合作關係以拓展銷售市場"},
]

recs = {}
for line in open(IN, encoding="utf-8"):
    d = json.loads(line)
    recs[d["id"]] = d

ok, bad, seen = [], [], set()
for r in rows:
    d = recs[r["id"]]
    already = set(a.rsplit(" (", 1)[0] + "|" + a.rsplit(" (", 1)[1].rstrip(")") for a in d.get("already", []))
    key = (r["id"], r["target"], r["relation"])
    errs = []
    if key in seen: errs.append("dup")
    if (r["target"] + "|" + r["relation"]) in already: errs.append("already")
    if len(r["quote"]) > 200: errs.append("quote>200")
    if r["target"] not in r["quote"]: errs.append("target not in quote")
    if not (r["quote"] in d["text"] or r["quote"] in d["title"]): errs.append("quote not substring of text/title")
    if r["quote"] in d["head"] and r["quote"] not in d["text"]: errs.append("quote only in head")
    if errs: bad.append((r["id"], r["target"], errs))
    else:
        ok.append(r); seen.add(key)

with open(OUT, "w", encoding="utf-8") as f:
    for r in ok:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("written", len(ok), "dropped", len(bad))
for b in bad: print("DROP", b)
