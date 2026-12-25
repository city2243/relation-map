import json,urllib.request,time,sys,os,re
contact=os.environ.get("SEC_CONTACT","").strip()
if not contact: sys.exit("SEC_CONTACT is not set")
H={"User-Agent":"relation-map-research "+contact}
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),"us"); os.makedirs(base,exist_ok=True)
def get(u):
    for k in range(3):
        try:
            time.sleep(0.4)
            return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=120).read()
        except Exception as e:
            if k==2: raise
            time.sleep(5)
T="NVDA AAPL AMD AVGO QCOM MSFT GOOGL AMZN META TSLA DELL HPQ SMCI MU INTC MRVL AMAT LRCX KLAC CSCO".split()
tk=json.loads(get("https://www.sec.gov/files/company_tickers.json"))
cik={v["ticker"]:v["cik_str"] for v in tk.values()}
mp=os.path.join(base,"manifest.json")
man=json.load(open(mp)) if os.path.exists(mp) else []
have={m["file"] for m in man}
def save(t,kind,period,filed,u,fn):
    out=os.path.join(base,t); os.makedirs(out,exist_ok=True); rel=f"{t}/{fn}"
    if rel in have: return
    b=get(u); open(os.path.join(out,fn),"wb").write(b); have.add(rel)
    man.append(dict(ticker=t,kind=kind,period=period,filed=filed,url=u,file=rel,bytes=len(b)))
for t in T:
    n=0
    try:
        c=cik[t]; d=json.loads(get(f"https://data.sec.gov/submissions/CIK{c:010d}.json")); f=d["filings"]["recent"]
        idx=range(len(f["form"]))
        ks=[i for i in idx if f["form"][i]=="10-K"][:1]
        qs=[i for i in idx if f["form"][i]=="10-Q"][:3]
        es=[i for i in idx if f["form"][i]=="8-K" and "2.02" in (f["items"][i] or "")][:4]
        for i in ks+qs:
            acc=f["accessionNumber"][i].replace("-",""); doc=f["primaryDocument"][i]; form=f["form"][i]
            save(t,form,f["reportDate"][i],f["filingDate"][i],f"https://www.sec.gov/Archives/edgar/data/{c}/{acc}/{doc}",f"{t}_{form}_{f['reportDate'][i]}.htm"); n+=1
        for i in es:
            acc=f["accessionNumber"][i].replace("-","")
            ix=json.loads(get(f"https://www.sec.gov/Archives/edgar/data/{c}/{acc}/index.json"))
            for it in ix["directory"]["item"]:
                nm=it["name"]; low=nm.lower()
                if re.search(r"ex-?_?99|exhibit99|ex99",low) and low.endswith((".htm",".html",".pdf")):
                    save(t,"8-K earnings exhibit",f["reportDate"][i],f["filingDate"][i],f"https://www.sec.gov/Archives/edgar/data/{c}/{acc}/{nm}",f"{t}_8-K_{f['filingDate'][i]}_{nm}"); n+=1
        print(t,"ok",n,"files",flush=True)
    except Exception as e: print(t,"ERR after",n,repr(e)[:200],flush=True)
    json.dump(man,open(mp,"w"),indent=1,ensure_ascii=False)
print("done",len(man),"files")
