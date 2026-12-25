import json, sys
base = "/tmp/claude-0/s/701532693709/scratchpad"
inp = {}
with open(f"{base}/mi2_in/g19.jsonl", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        r = json.loads(line)
        inp[r["id"]] = r
RELS = {"investee","divested","share_seller","share_buyer","acquirer_of","acquired_by","merger_party","joint_venture_partner","contract_counterparty","litigation_counterparty"}
STAT = {"completed_or_decided","proposed","terminated","unknown"}
rows = [json.loads(l) for l in open(f"{base}/mi2_out/g19.jsonl", encoding="utf-8") if l.strip()]
ok, seen = [], set()
for r in rows:
    rec = inp.get(r["id"])
    if rec is None:
        print("DROP no id", r["id"]); continue
    if r["relation"] not in RELS or r["status"] not in STAT:
        print("DROP enum", r); continue
    q = r["quote"]
    if len(q) > 200:
        print("DROP long", r["id"]); continue
    if q not in rec["text"] and q not in rec["title"]:
        print("DROP quote not in text/title", r["id"], r["target"]); continue
    if r["target"] not in q:
        print("DROP target not in quote", r["id"], r["target"]); continue
    key = (r["id"], r["target"], r["relation"])
    if key in seen:
        print("DROP dup", key); continue
    seen.add(key)
    ok.append(r)
with open(f"{base}/mi2_out/g19.jsonl", "w", encoding="utf-8") as f:
    for r in ok:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("written", len(ok), "of", len(rows))
