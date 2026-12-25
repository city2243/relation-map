import pandas as pd,json,time,urllib.request,urllib.parse,os
b=pd.read_csv("finlab/company_basic_info.csv",dtype=str).fillna("")
out="gcis/directors.jsonl"; done={json.loads(l)["stock_id"] for l in open(out)} if os.path.exists(out) else set()
f=open(out,"a"); err=0
for _,r in b.iterrows():
    sid,tax=r.stock_id,r["營利事業統一編號"].strip()
    if sid in done or not tax.isdigit(): continue
    u="https://data.gcis.nat.gov.tw/od/data/api/4E5F7653-1B91-4DDC-99D5-468530FAE396?$format=json&$filter="+urllib.parse.quote(f"Business_Accounting_NO eq {tax}")+"&$skip=0&$top=100"
    try:
        req=urllib.request.Request(u,headers={"User-Agent":"research-client"})
        t=urllib.request.urlopen(req,timeout=30).read().decode("utf-8","replace")
        d=json.loads(t) if t.strip() else []
        f.write(json.dumps({"stock_id":sid,"tax_id":tax,"rows":d},ensure_ascii=False)+"\n"); f.flush(); err=0
    except Exception as e:
        err+=1; print(sid,"ERR",str(e)[:80],flush=True)
        if err>=15: print("too many errors, stop",flush=True); break
        time.sleep(5)
    time.sleep(0.6)
print("done")
