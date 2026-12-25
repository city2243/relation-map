import re,glob,os,sys,collections,pandas as pd,unicodedata
sys.path.insert(0,"."); 
b=pd.read_csv("finlab/company_basic_info.csv",dtype=str).fillna("")
nz=lambda s:unicodedata.normalize("NFKC",str(s)).strip()
TW={}
for _,r in b.iterrows():
    for n in (re.sub(r"股份有限公司|有限公司","",nz(r["公司名稱"])),nz(r["公司簡稱"]),nz(r["公司簡稱"]).replace("-KY","").replace("*","")):
        if len(n)>=2: TW.setdefault(n,r.stock_id)
TWS=dict(zip(b.stock_id,b["公司簡稱"]))
rows=[]
for f in glob.glob("dl/Timeverse_My-TW-Coverage/Pilot_Reports/*/*.md"):
    sid=os.path.basename(f).split("_")[0]; t=open(f,encoding="utf-8").read()
    m=re.search(r"## 供應鏈位置(.*?)(?=\n## 財務概況|\Z)",t,re.S)
    if not m: continue
    sec=None
    for line in m.group(1).split("\n"):
        s=line.strip()
        if s.startswith("### 主要客戶"): sec=("客戶","主要客戶");continue
        if s.startswith("### 主要供應商"): sec=("供應商","主要供應商");continue
        if s.startswith("## 主要客戶及供應商"): sec=None;continue
        h=re.match(r"\*\*(上游|中游|下游)",s)
        if h: sec={"上游":("供應商","上游"),"下游":("客戶","下游"),"中游":None}[h.group(1)]; 
        if s.startswith("###") and not sec: sec=None
        if not sec: continue
        for w in re.findall(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]",s):
            rows.append((sid,sec[0],sec[1],nz(w),re.sub(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]",r"\1",s)[:300]))
d=pd.DataFrame(rows,columns=["sid","role","sec","ent","line"]).drop_duplicates(["sid","role","sec","ent"])
d["code"]=d.ent.map(lambda x:TW.get(x,""))
d=d[d.code!=d.sid]
d.to_pickle("tv_raw.pkl")
print(len(d),d.sid.nunique(),(d.code!="").sum())
u=d[d.code==""].ent.value_counts()
cj=u[[bool(re.search(r"[一-鿿]",x)) for x in u.index]]; en=u[[not re.search(r"[一-鿿]",x) for x in u.index]]
print("CJK unresolved",len(cj),cj.sum()); print(" ".join(f"{k}:{v}" for k,v in cj.head(260).items()))
print("EN",len(en),en.sum()); print(" ".join(f"{k}:{v}" for k,v in en.head(330).items()))
