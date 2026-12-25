import json,glob,csv,re,os
import pandas as pd
REL={"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","customer","distributor","licensor","licensee","partner","joint_venture","investee","subsidiary","acquirer_of","acquired_by","lender_or_financing","litigation_counterparty","competitor","other"}
norm=lambda s:re.sub(r"\s+"," ",str(s)).strip()
man={}
for d in("us","us2"):
    for m in json.load(open(f"{d}/manifest.json")): man[(m["ticker"],m["kind"],m["period"])]=m; man.setdefault((m["ticker"],"name"),m.get("name",""))
rows=[];bad=[];cnt={}
REDO={os.path.basename(f)[:-6] for f in glob.glob("out3/*.jsonl")}
for od,cd in(("out","cand"),("out2","cand2"),("out3","cand3"),("out4","cand4")):
    for f in sorted(glob.glob(f"{od}/*.jsonl")):
        t=os.path.basename(f)[:-6]
        if od!="out3" and t in REDO: continue
        T=norm("\n".join(open(x).read() for x in glob.glob(f"{cd}/{t}_*.txt")))
        for n,l in enumerate(open(f),1):
            l=l.strip()
            if not l: continue
            try: r=json.loads(l)
            except Exception: bad.append((t,n,"json")); continue
            q=norm(r.get("quote","")); tg=norm(r.get("target",""))
            if not q or q not in T: bad.append((t,n,"quote_not_in_source",tg)); continue
            if r.get("relation") not in REL: bad.append((t,n,"bad_relation",tg)); continue
            first=re.split(r"[ ,(]",tg)[0].lower()
            if first and first not in q.lower(): bad.append((t,n,"target_not_in_quote",tg)); continue
            m=man.get((t,r.get("form"),r.get("period")),{})
            rows.append(dict(來源公司=t,對象=tg,關係類型=r["relation"],方向=r.get("direction",""),確定性=r.get("certainty",""),文件=r.get("form",""),期間=r.get("period",""),申報日=m.get("filed",""),原句=q,來源網址=m.get("url","")))
            cnt[t]=cnt.get(t,0)+1
json.dump(rows,open("merged_raw.json","w"),ensure_ascii=False)
print("kept",len(rows),"rejected",len(bad),"tickers",len(cnt))
from collections import Counter
print(Counter(b[2] for b in bad)); print([b for b in bad if b[2]!="target_not_in_quote"][:15]); print([b for b in bad if b[2]=="target_not_in_quote"][:25])
