import json, os
BASE = "/tmp/claude-0/s/701532693709/scratchpad"
recs = {}
order = []
for l in open(os.path.join(BASE, "mi_in/g15.jsonl"), encoding="utf-8"):
    r = json.loads(l)
    recs[r["id"]] = r
    order.append(r["id"])
RELS = {"investee","divested","share_seller","share_buyer","acquirer_of","acquired_by",
        "merger_party","joint_venture_partner","contract_counterparty","litigation_counterparty"}
STATS = {"completed_or_decided","proposed","terminated","unknown"}
out, seen, bad = [], set(), []
for n, l in enumerate(open(os.path.join(BASE, "mi_g15_rows.txt"), encoding="utf-8"), 1):
    l = l.rstrip("\n")
    if not l:
        continue
    parts = l.split("|", 4)
    if len(parts) != 5:
        bad.append((n, "format", l)); continue
    rid, target, rel, st, quote = parts
    if rid not in recs:
        bad.append((n, "unknown id", l)); continue
    r = recs[rid]
    src = r["title"] + "\n" + r["text"]
    if rel not in RELS or st not in STATS:
        bad.append((n, "enum", l)); continue
    if len(quote) > 200:
        bad.append((n, "quote too long", l)); continue
    if quote not in src:
        bad.append((n, "quote not substring", l)); continue
    if target not in quote:
        bad.append((n, "target not in quote", l)); continue
    key = (rid, target, rel)
    if key in seen:
        bad.append((n, "duplicate", l)); continue
    seen.add(key)
    out.append({"id": rid, "target": target, "relation": rel, "status": st, "quote": quote})
os.makedirs(os.path.join(BASE, "mi_out"), exist_ok=True)
with open(os.path.join(BASE, "mi_out/g15.jsonl"), "w", encoding="utf-8") as f:
    for o in out:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
print("rows written:", len(out))
print("dropped:", len(bad))
for b in bad:
    print(b)
ids_with = {o["id"] for o in out}
zero = [i for i in order if i not in ids_with]
print("input records:", len(order), "records with zero rows:", len(zero))
print("zero ids:", zero)
