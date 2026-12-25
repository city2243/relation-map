#!/usr/bin/env python3
# usage: python3 ibkr_add.py GROUP  (reads JSON lines on stdin, appends to ibkr_out/gGROUP.jsonl, skipping stock_ids already present)
import sys,json,os
g=sys.argv[1]; p=f"/tmp/claude-0/s/701532693709/scratchpad/{sys.argv[2] if len(sys.argv)>2 else "ibkr_out"}/g{g}.jsonl"
have={json.loads(l)["stock_id"] for l in open(p)} if os.path.exists(p) else set()
n=0
with open(p,"a") as f:
    for l in sys.stdin:
        l=l.strip()
        if not l: continue
        r=json.loads(l); assert "stock_id" in r and ("links" in r or "error" in r or "groups" in r), l
        if r["stock_id"] in have: continue
        f.write(json.dumps(r,ensure_ascii=False)+"\n"); have.add(r["stock_id"]); n+=1
print("added",n,"total",len(have))
