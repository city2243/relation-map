import json,urllib.request,time,sys,os,re,html
H={"User-Agent":"relation-map-research "+os.environ["SEC_CONTACT"].strip()}
def get(u):
    for k in range(3):
        try:
            time.sleep(0.3); return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=120).read()
        except Exception as e:
            if k==2: raise
            time.sleep(5)
os.makedirs("us3",exist_ok=True); os.makedirs("ex21",exist_ok=True)
T="""PI AEHR ALGM NVEC PLAB VECO KLIC CAMT NVMI ACMR AXTI IPGP VIAV CALX DGII CMBM CSIQ SEDG ARRY RUN LCID CRSR TBCH HEAR PENG VICR AEIS POWL POET LWLG OLED KOPN DAKT TTMI INDI CEVA SGH GCT MRAM PXLW QUIK ATOM LASR VSH AVT ARW SNX CDW CHT NIO XPEV LI STLA NOK ERIC QCOM0 BHE PLXS KE CTS ROG LFUS BELFB MEI OSIS ITRI NOVT COMM ADTN INFN HLIT VSAT GILT SATS IRDM GSAT AVNW CLFD LUMN DELL0 ZM TWLO NET SNOW""".split()
T=[t for t in T if not t.endswith("0")]
tk=json.loads(get("https://www.sec.gov/files/company_tickers.json")); cik={v["ticker"]:v["cik_str"] for v in tk.values()}
man=[]
for t in T:
    try:
        c=cik[t]; d=json.loads(get(f"https://data.sec.gov/submissions/CIK{c:010d}.json")); f=d["filings"]["recent"]
        i=[k for k,x in enumerate(f["form"]) if x in("10-K","20-F","40-F")][0]
        acc=f["accessionNumber"][i].replace("-",""); doc=f["primaryDocument"][i]; form=f["form"][i]
        u=f"https://www.sec.gov/Archives/edgar/data/{c}/{acc}/{doc}"; b=get(u); fn=f"{t}_{form}_{f['reportDate'][i]}.htm"
        open(f"us3/{fn}","wb").write(b)
        man.append(dict(ticker=t,name=d["name"],kind=form,period=f["reportDate"][i],filed=f["filingDate"][i],url=u,file=fn,bytes=len(b)))
    except Exception as e: print(t,"ERR",repr(e)[:100],flush=True)
json.dump(man,open("us3/manifest.json","w"),indent=1); print("batch3",len(man),"of",len(T),flush=True)
# 子公司清單附件 (EX-21 / EX-8.1)
allm=[]
for d in("us","us2","us3"):
    for m in json.load(open(f"{d}/manifest.json")):
        if m["kind"] in("10-K","20-F","40-F"): allm.append(m)
ex=[]
for m in allm:
    try:
        base=m["url"].rsplit("/",1)[0]; ix=json.loads(get(base+"/index.json"))
        c=[it["name"] for it in ix["directory"]["item"] if re.search(r"ex[-_]?(hibit)?[-_]?(21|8[-_.]?1)",it["name"].lower()) and it["name"].lower().endswith((".htm",".html",".txt"))]
        if not c: continue
        b=get(base+"/"+c[0]); fn=f"ex21/{m['ticker']}_{c[0]}"; open(fn,"wb").write(b)
        ex.append(dict(ticker=m["ticker"],name=m.get("name",""),period=m["period"],url=base+"/"+c[0],file=fn))
    except Exception as e: print(m["ticker"],"EX ERR",repr(e)[:80],flush=True)
json.dump(ex,open("ex21/manifest.json","w"),indent=1); print("ex21",len(ex),"of",len(allm))
