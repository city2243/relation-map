import pandas as pd,json,glob,re
b=pd.read_csv("finlab/company_basic_info.csv",dtype=str).fillna(""); TWS=dict(zip(b.stock_id,b["公司簡稱"])); FULL=dict(zip(b.stock_id,b["公司名稱"])); EN=dict(zip(b.stock_id,b["英文簡稱"]))
c={}
for f in glob.glob("tv_out/e*.jsonl"):
    for l in open(f):
        if l.strip(): r=json.loads(l); c[r["ent"]]=r
d=pd.read_pickle("tv_raw.pkl")
print("classified",len(c),"missing",len(set(d[d.code==""].ent)-set(c)))
bad=[];sus=[]
for e,r in c.items():
    t=r.get("tw","")
    if t and t not in TWS: bad.append((e,t)); r["tw"]=""
    elif t:
        s=TWS[t].replace("-KY","").replace("*","")
        ok=any(ch in e or ch in r.get("canon","") for ch in s) or re.sub(r"[^a-z]","",e.lower())[:4] in re.sub(r"[^a-z]","",EN[t].lower())
        if not ok: sus.append((e,t,TWS[t],EN[t]))
print("bad codes",len(bad),bad[:20]); print("suspect",len(sus)); [print(x) for x in sus]
json.dump(c,open("tv_class.json","w"),ensure_ascii=False)
if "9914" in TWS: c["Merida"]["tw"]="9914"
d["kind"]=[ "company" if x else c[e]["kind"] for e,x in zip(d.ent,d.code)]
d["canon"]=[TWS[x] if x else (c[e].get("canon") or e) for e,x in zip(d.ent,d.code)]
d["code"]=[x or c[e].get("tw","") for e,x in zip(d.ent,d.code)]
d["canon"]=[TWS[x] if x else n for n,x in zip(d.canon,d.code)]
d["mkt"]=["台" if x else c.get(e,{}).get("mkt","") for e,x in zip(d.ent,d.code)]
k=d[d.kind.isin(["company","gov"])&(d.code!=d.sid)&d.sid.isin(TWS)].copy()
k=k.sort_values("sec",key=lambda s:s.map({"主要客戶":0,"主要供應商":0,"上游":1,"下游":1})).drop_duplicates(["sid","role","canon"])
k["簡稱"]=k.sid.map(TWS)
out=k.rename(columns={"sid":"代號","role":"對象角色","sec":"段落","ent":"原文名稱","canon":"對象","code":"對象台股代號","mkt":"對象市場","kind":"對象類型","line":"原文"})[["代號","簡稱","對象角色","段落","對象","對象台股代號","對象市場","對象類型","原文名稱","原文"]].sort_values(["代號","對象角色","對象"])
out.to_csv("台股_客戶供應商_研究筆記庫.csv",index=False,encoding="utf-8-sig")
cu=k[k.role=="客戶"]; su=k[k.role=="供應商"]
def E(x,a_is_sid):
    s=dict(cat="供應鏈",sub=x.sec+"(研究筆記庫)",sem="A供貨給B",disc=x["簡稱"],share="",amt="",per="2026-03版",lvl="C 第三方整理(研究筆記)",src="My-TW-Coverage研究筆記",ev=x.line,url="https://github.com/Timeverse/My-TW-Coverage",st="")
    me=dict(n=x["簡稱"],c=x.sid,m="台"); ot=dict(n=x.canon,c=x.code,m=x.mkt if x.mkt in("台","美","日") else "")
    a,b=(me,ot) if a_is_sid else (ot,me)
    return dict(A=a["n"],Ac=a["c"],Am=a["m"],B=b["n"],Bc=b["c"],Bm=b["m"],**s)
e=pd.DataFrame([E(x,True) for _,x in cu.iterrows()]+[E(x,False) for _,x in su.iterrows()])
e.to_csv("extra_edges_tvcov.csv",index=False)
print(len(k),k.sid.nunique(),k.role.value_counts().to_dict(),k.sec.value_counts().to_dict(),"tw cp",(k.code!="").sum(),k.kind.value_counts().to_dict())
print(d.kind.value_counts().to_dict())
