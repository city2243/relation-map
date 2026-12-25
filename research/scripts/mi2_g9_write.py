import json, re
base = "/tmp/claude-0/s/701532693709/scratchpad"
src = f"{base}/mi2_in/g9.jsonl"
dst = f"{base}/mi2_out/g9.jsonl"

rows = [
    {"id": "M0033", "target": "台塑美國公司", "relation": "acquirer_of",
     "status": "completed_or_decided",
     "quote": "為提升營運綜效，交換取得台塑美國公司股權"},
]

recs = {}
for line in open(src, encoding="utf-8"):
    r = json.loads(line)
    recs[r["id"]] = r

RELS = {"investee","divested","share_seller","share_buyer","acquirer_of","acquired_by",
        "merger_party","joint_venture_partner","contract_counterparty","litigation_counterparty"}
STATUS = {"completed_or_decided","proposed","terminated","unknown"}

seen = set()
ok = []
for row in rows:
    r = recs.get(row["id"])
    assert r is not None, row["id"]
    assert row["relation"] in RELS and row["status"] in STATUS
    assert len(row["quote"]) <= 200
    assert row["quote"] in r["text"] or row["quote"] in r["title"], ("quote not in text/title", row["id"])
    assert row["target"] in row["quote"], ("target not in quote", row["id"])
    # not already extracted in first pass
    assert (row["target"], row["relation"]) not in {
        (a.rsplit(" (",1)[0], a.rsplit(" (",1)[1].rstrip(")")) for a in r["already"]}
    key = (row["id"], row["target"], row["relation"])
    assert key not in seen
    seen.add(key)
    ok.append(row)

with open(dst, "w", encoding="utf-8") as f:
    for row in ok:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
print("input records:", len(recs), "rows written:", len(ok))
