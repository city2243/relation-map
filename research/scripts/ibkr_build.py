import json,glob,pandas as pd,csv
tw={r.stock_id:r["公司簡稱"] for _,r in pd.read_csv("finlab/company_basic_info.csv",dtype=str).fillna("").iterrows()}
comp={}  # (sid, key or name) -> dict
def put(sid,name,key,sym,ex,desc="",rank=""):
    k=(sid,key or name)
    d=comp.setdefault(k,dict(sid=sid,name=name,key=key,sym=sym,ex=ex,desc="",rank=""))
    if desc: d["desc"]=desc
    if rank!="": d["rank"]=rank
    if sym and not d["sym"]: d["sym"]=sym; d["ex"]=ex
nm={}
def rd(pat):
    for f in sorted(glob.glob(pat)):
        for l in open(f):
            l=l.strip()
            if l:
                try: yield json.loads(l)
                except: print("bad",f)
for r in rd("ibkr_out/g*.jsonl"):
    if r.get("name"): nm[r["stock_id"]]=r["name"]
    for x in r.get("links",[]) or []: put(r["stock_id"],x[0],x[3] if len(x)>3 else "",x[1],x[2])
other=[]; got=set(); allq=set()
for r in rd("ibkr2_out/g*.jsonl"):
    allq.add(r["stock_id"])
    if r.get("name"): nm[r["stock_id"]]=r["name"]
    for t,v in (r.get("groups") or {}).items():
        got.add(r["stock_id"])
        for x in v:
            x=list(x)+["","","",""]
            if t=="company_competitor": put(r["stock_id"],x[0],x[1],x[2],x[3])
            else: other.append([r["stock_id"],tw.get(r["stock_id"],""),r.get("name",""),{"company_theme":"題材","company_product":"產品","company_country":"國家","company_region":"地區"}.get(t,t),x[0]])
for r in rd("ibkr3_out/*.jsonl"):
    for x in r.get("links",[]) or []: put(r["stock_id"],x["competitor"],x.get("key",""),x.get("symbol",""),x.get("exchange",""),x.get("description",""),x.get("rank",""))
rows=[]
for d in comp.values():
    istw=d["ex"] in("TWSE","TPEX") and d["sym"] in tw
    mkt="台" if istw else ("日" if d["ex"] in("TSEJ","TSE.JPN") or d["key"].startswith("JP") else ("美" if d["key"].startswith("US") else ""))
    rows.append(dict(代號=d["sid"],簡稱=tw.get(d["sid"],""),英文名=nm.get(d["sid"],""),競爭對手=d["name"],對手代號=d["sym"],對手交易所=d["ex"],對手ISIN=d["key"],對手市場=mkt,對手台股代號=d["sym"] if istw else "",排序=d["rank"],說明=d["desc"]))
c=pd.DataFrame(rows).sort_values(["代號","排序","競爭對手"])
c.to_csv("台股_競爭對手_IBKR全台股.csv",index=False,encoding="utf-8-sig")
o=pd.DataFrame(other,columns=["代號","簡稱","英文名","類型","名稱"]).drop_duplicates()
o.to_csv("台股_題材產品地區_IBKR全台股.csv",index=False,encoding="utf-8-sig")
e=pd.DataFrame(dict(A=c.簡稱.where(c.簡稱!="",c.英文名),Ac=c.代號,Am="台",B=[tw.get(t,n) if t else n for t,n in zip(c.對手台股代號,c.競爭對手)],Bc=c.對手台股代號,Bm=c.對手市場,cat="競爭",sub="競爭對手(IBKR)",sem="A與B競爭",disc="",share="",amt="",per="2026-12查詢",lvl="D 第三方資料庫(二手)",src="IBKR公司關聯",ev=c.說明.str[:300],url="",st=""))
e.to_csv("extra_edges_ibkr.csv",index=False)
print("competitor links",len(c),"companies",c.代號.nunique(),"with desc",(c.說明!="").sum(),"tw counterparty",(c.對手台股代號!="").sum())
print("other",len(o),o.類型.value_counts().to_dict(),"companies",o.代號.nunique())
print("round2 queried",len(allq),"with groups",len(got)); print(c.對手交易所.value_counts().head(12).to_dict())
