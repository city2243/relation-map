import json, sys
BASE = "/tmp/claude-0/s/701532693709/scratchpad"
REL = {"investee","divested","share_seller","share_buyer","acquirer_of","acquired_by","merger_party","joint_venture_partner","contract_counterparty","litigation_counterparty"}
STAT = {"completed_or_decided","proposed","terminated","unknown"}
recs = {}
for l in open(f"{BASE}/mi_in/g4.jsonl", encoding="utf-8"):
    r = json.loads(l); recs.setdefault(r["id"], r)
out, drop, seen = [], [], set()
for n, l in enumerate(open(f"{BASE}/mi_g4_stage.jsonl", encoding="utf-8"), 1):
    row = json.loads(l)
    r = recs.get(row["id"])
    why = None
    if r is None: why = "unknown id"
    elif row["relation"] not in REL: why = "bad relation"
    elif row["status"] not in STAT: why = "bad status"
    elif len(row["quote"]) > 200: why = "quote too long"
    elif row["target"] not in row["quote"]: why = "target not in quote"
    elif not (row["quote"] in r["title"] or row["quote"] in r["text"]): why = "quote not substring"
    elif (row["id"], row["target"], row["relation"]) in seen: why = "duplicate"
    if why:
        drop.append((n, row["id"], row["target"], why)); continue
    seen.add((row["id"], row["target"], row["relation"]))
    out.append({"id": row["id"], "target": row["target"], "relation": row["relation"], "status": row["status"], "quote": row["quote"]})
with open(f"{BASE}/mi_out/g4.jsonl", "w", encoding="utf-8") as f:
    for o in out: f.write(json.dumps(o, ensure_ascii=False) + "\n")
print("input records:", len(recs))
print("rows written:", len(out))
print("records with >=1 row:", len({o["id"] for o in out}))
print("records with zero rows:", sorted(set(recs) - {o["id"] for o in out}))
print("dropped:", len(drop))
for d in drop: print("  DROP", d)
