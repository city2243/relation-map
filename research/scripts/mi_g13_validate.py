import json, sys
base = "/tmp/claude-0/s/701532693709/scratchpad"
inp = {}
for l in open(f"{base}/mi_in/g13.jsonl", encoding="utf-8"):
    d = json.loads(l)
    inp[d["id"]] = d
REL = {"investee","divested","share_seller","share_buyer","acquirer_of","acquired_by","merger_party","joint_venture_partner","contract_counterparty","litigation_counterparty"}
ST = {"completed_or_decided","proposed","terminated","unknown"}
rows, seen, dropped = [], set(), []
for l in open(f"{base}/mi_out/g13.jsonl", encoding="utf-8"):
    if not l.strip():
        continue
    r = json.loads(l)
    rec = inp.get(r["id"])
    why = None
    if rec is None: why = "bad id"
    elif r["relation"] not in REL: why = "bad relation"
    elif r["status"] not in ST: why = "bad status"
    elif len(r["quote"]) > 200: why = "quote too long"
    elif r["quote"] not in (rec["title"] + "\n" + rec["text"]): why = "quote not substring"
    elif r["target"] not in r["quote"]: why = "target not in quote"
    elif (r["id"], r["target"], r["relation"]) in seen: why = "duplicate"
    if why:
        dropped.append((r["id"], r["target"], why))
    else:
        seen.add((r["id"], r["target"], r["relation"]))
        rows.append(r)
with open(f"{base}/mi_out/g13.jsonl", "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
with_rows = {r["id"] for r in rows}
zero = [i for i in inp if i not in with_rows]
print("input records:", len(inp))
print("rows written:", len(rows))
print("dropped:", dropped)
print("records with zero rows:", len(zero), zero)
