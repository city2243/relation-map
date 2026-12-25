import json,glob,csv,re,os
REL={"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee","partner","joint_venture","investee","subsidiary","acquirer_of","acquired_by","lender_or_financing","litigation_counterparty","competitor","other"}
man={(m["ticker"],m["kind"],m["period"]):m for m in json.load(open("us/manifest.json"))}
src={}
def text(t):
    if t not in src: src[t]="\n".join(open(f).read() for f in glob.glob(f"cand/{t}_*.txt"))
    return src[t]
norm=lambda s:re.sub(r"\s+"," ",s).strip()
rows=[];bad=[]
for f in sorted(glob.glob("out/*.jsonl")):
    t=os.path.basename(f)[:-6]; T=norm(text(t))
    for n,l in enumerate(open(f),1):
        l=l.strip()
        if not l: continue
        try: r=json.loads(l)
        except Exception as e: bad.append((t,n,"json")); continue
        q=norm(r.get("quote",""))
        why=None
        if not q or q not in T: why="quote_not_in_source"
        elif r.get("relation") not in REL: why="bad_relation"
        elif norm(r.get("target","")).lower()[:6] not in q.lower() and norm(r.get("target","")).split()[0].lower() not in q.lower(): why="target_not_in_quote"
        if why: bad.append((t,n,why,r.get("target"))); continue
        m=man.get((t,r.get("form"),r.get("period")),{})
        rows.append(dict(來源公司=t,對象=norm(r["target"]),關係類型=r["relation"],方向=r.get("direction",""),確定性=r.get("certainty",""),文件=r.get("form",""),期間=r.get("period",""),申報日=m.get("filed",""),原句=q,來源網址=m.get("url","")))
w=csv.DictWriter(open("美股_公司關聯表_試點.csv","w",newline="",encoding="utf-8-sig"),fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
print("kept",len(rows),"rejected",len(bad)); print(Counter(r["來源公司"] for r in rows)); print(Counter(r["關係類型"] for r in rows)); print(bad[:40])
