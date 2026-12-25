import json, sys
base = "/tmp/claude-0/s/701532693709/scratchpad"
inp = [json.loads(l) for l in open(f"{base}/mi2_in/g3.jsonl", encoding="utf-8")]
byid = {r["id"]: r for r in inp}
rows = [
    ("M0561", "元大投信", "merger_party", "proposed", "元大投信成為元大金控百分之百持股之子公司"),
    ("M0796", "奕力", "investee", "completed_or_decided", "間接取得奕力合計23.83%股權"),
    ("M0744", "Vista Acquisition Corp., Inc.", "share_buyer", "completed_or_decided", "與Walmart Inc.及其子公司Vista Acquisition Corp., Inc.簽訂的Agreement and Plan of Merger"),
    ("M0365", "補丁公司", "contract_counterparty", "completed_or_decided", "本公司與補丁公司進行策略合作開發客製化超高頻寬記憶體"),
]
out = []
seen = set()
for id_, target, rel, status, quote in rows:
    r = byid[id_]
    assert target in quote, (id_, "target not in quote")
    assert len(quote) <= 200
    assert quote in r["text"] or quote in r["title"], (id_, "quote not in text/title")
    key = (id_, target, rel)
    assert key not in seen
    seen.add(key)
    ann = [a for a in r["already"]]
    assert not any(a.startswith(target + " (") and a.endswith("(" + rel + ")") for a in ann)
    out.append({"id": id_, "target": target, "relation": rel, "status": status, "quote": quote})
with open(f"{base}/mi2_out/g3.jsonl", "w", encoding="utf-8") as f:
    for o in out:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
print("rows written:", len(out))
