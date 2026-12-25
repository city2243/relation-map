import json,sys
for n in ["twse","tpex"]:
    d=json.load(open(f"/tmp/claude-0/s/701532693709/scratchpad/twopen/swagger/{n}.json",encoding="utf-8-sig"))
    print("=====",n,d.get("servers"),len(d["paths"]))
    for p,v in d["paths"].items():
        o=v.get("get") or list(v.values())[0]
        s=o.get("summary","").strip()
        if n=="twse" and ("t187ap46" in p or "t187ap06" in p or "t187ap07" in p): continue
        print(p.replace("/opendata/","~"),"|",s)
