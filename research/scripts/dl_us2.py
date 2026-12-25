import json,urllib.request,time,sys,os
H={"User-Agent":"relation-map-research "+os.environ["SEC_CONTACT"].strip()}
base="us2"; os.makedirs(base,exist_ok=True)
def get(u):
    for k in range(3):
        try:
            time.sleep(0.35); return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=120).read()
        except Exception as e:
            if k==2: raise
            time.sleep(5)
T="""TXN ADI MCHP ON NXPI SWKS QRVO CRUS LSCC MPWR SLAB SYNA AMBA CRDO ALAB RMBS SITM POWI DIOD AOSL NVTS WOLF MTSI SMTC MXL AMKR ENTG ONTO TER COHU FORM ACLS UCTT ICHR MKSI CDNS SNPS GFS ARM
ANET HPE NTAP PSTG WDC STX SNDK IBM ORCL CIEN LITE COHR FN AAOI CLS FLEX JBL SANM VRT APH TEL GLW KEYS ZBRA GRMN LOGI SONO GPRO UI NTGR EXTR FFIV ENPH FSLR GM F RIVN
TSM UMC ASX IMOS HIMX SIMO ASML STM SONY TM HMC TSEM""".split()
tk=json.loads(get("https://www.sec.gov/files/company_tickers.json")); cik={v["ticker"]:v["cik_str"] for v in tk.values()}
man=[]
for t in T:
    try:
        c=cik[t]; d=json.loads(get(f"https://data.sec.gov/submissions/CIK{c:010d}.json")); f=d["filings"]["recent"]
        i=[k for k,x in enumerate(f["form"]) if x in("10-K","20-F","40-F")][0]
        acc=f["accessionNumber"][i].replace("-",""); doc=f["primaryDocument"][i]; form=f["form"][i]
        u=f"https://www.sec.gov/Archives/edgar/data/{c}/{acc}/{doc}"; b=get(u); fn=f"{t}_{form}_{f['reportDate'][i]}.htm"
        open(f"{base}/{fn}","wb").write(b)
        man.append(dict(ticker=t,name=d["name"],kind=form,period=f["reportDate"][i],filed=f["filingDate"][i],url=u,file=fn,bytes=len(b)))
    except Exception as e: print(t,"ERR",repr(e)[:120],flush=True)
json.dump(man,open(f"{base}/manifest.json","w"),indent=1); print("done",len(man),"of",len(T))
