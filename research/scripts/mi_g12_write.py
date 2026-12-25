import json
IN = "/tmp/claude-0/s/701532693709/scratchpad/mi_in/g12.jsonl"
DRAFT = "/tmp/claude-0/s/701532693709/scratchpad/mi_g12_draft.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi_out/g12.jsonl"
RELS = {"investee","divested","share_seller","share_buyer","acquirer_of","acquired_by","merger_party","joint_venture_partner","contract_counterparty","litigation_counterparty"}
STAT = {"completed_or_decided","proposed","terminated","unknown"}
src = {}
n_in = 0
for l in open(IN, encoding="utf-8"):
    r = json.loads(l); src[r["id"]] = r; n_in += 1
rows, seen, dropped = [], set(), []
for l in open(DRAFT, encoding="utf-8"):
    r = json.loads(l)
    k = (r["id"], r["target"], r["relation"])
    s = src.get(r["id"])
    ok = (s is not None and r["relation"] in RELS and r["status"] in STAT
          and len(r["quote"]) <= 200 and r["target"] in r["quote"]
          and r["quote"] in (s["title"] + "\n" + s["text"]) and k not in seen)
    if ok:
        seen.add(k); rows.append({"id": r["id"], "target": r["target"], "relation": r["relation"], "status": r["status"], "quote": r["quote"]})
    else:
        dropped.append(k)
with open(OUT, "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
zero = sorted(set(src) - set(r["id"] for r in rows))
print("input records", n_in, "rows written", len(rows), "dropped", dropped, "zero-row records", len(zero), zero)
