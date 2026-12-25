import json,re
B="/tmp/claude-0/s/701532693709/scratchpad/twopen/swagger/"
for n in ["twse","tpex"]:
    d=json.load(open(B+n+".json",encoding="utf-8-sig"))
    comp=d.get("components",{}).get("schemas",{}) or d.get("definitions",{})
    def props(s,depth=0):
        if depth>4 or not isinstance(s,dict): return []
        if "$ref" in s: return props(comp.get(s["$ref"].split("/")[-1],{}),depth+1)
        if "items" in s: return props(s["items"],depth+1)
        return list(s.get("properties",{}).keys())
    for p,v in d["paths"].items():
        o=v.get("get") or list(v.values())[0]
        r=o.get("responses",{}).get("200",{})
        sch=r.get("schema") or next(iter(r.get("content",{}).values()),{}).get("schema",{})
        f=props(sch)
        hit=[x for x in f if re.search("關係|保證|貸與|投資|大陸|子公司|客戶|供應|主要|營業項目|產品|集團|承銷|受託|關聯|合併|併購|持股|控制|競業|兼任|法人",x) ]
        if hit and not re.search("t187ap06_|t187ap07_",p): print(n,p,o.get("summary"),"::",hit[:12])
