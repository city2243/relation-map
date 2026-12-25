import json,glob,yaml,pandas as pd,collections
B="dl/Sinotrade_shioaji-data/v1/"
ent={e["id"]:e for e in json.load(open(B+"global/entities/entities.json"))}
ev={}
import re
for f in glob.glob(B+"tw/companies/*.yaml"):
    t=open(f).read(); m=re.search(r'^evidence:\n((?:[ ].*\n?)+)',t,re.M)
    d=yaml.safe_load('evidence:\n'+m.group(1)) if m else {}
    for k,v in (d.get("evidence") or {}).items(): ev[k]=v
print("evidence",len(ev))
E_=json.load(open(B+"tw/relations/edges.json"))
T={"supplier":"供應商→客戶","subsidiary":"母子公司","transaction":"交易/併購","partner":"合作","competitor":"競爭"}
nm=lambda i:ent.get(i,{}).get("name",i)
code=lambda i:i[3:] if i.startswith("tw.") else ""
rows=[]
for e in E_:
    es=[ev.get(x,{}) for x in e.get("evidence",[])]; e0=es[0] if es else {}
    sh="; ".join(f'{s.get("pct","")}% {s.get("basis","")} {s.get("period","")}'.strip() if isinstance(s,dict) else str(s) for s in e.get("shares",[]))
    rows.append(dict(資料來源="永豐shioaji-data(AI整理,第三方)",類型=T.get(e["type"],e["type"]),方向="有向(來源→對象)" if e["direction"]=="directed" else "無向",來源=nm(e["src"]),來源代號=code(e["src"]),來源地區=e["src"].split(".")[0],對象=nm(e["dst"]),對象代號=code(e["dst"]),對象地區=e["dst"].split(".")[0],說明="；".join(e.get("details") or [e.get("detail") or ""]),比重=sh,金額=e.get("amount") or "",資料時點=e.get("as_of") or "",事件日=e.get("event_date") or "",證據等級=e.get("evidence_level"),出處數=len(es),出處發布者=e0.get("publisher",""),出處標題=e0.get("title",""),出處位置=e0.get("locator",""),出處日期=e0.get("published_date",""),出處網址=e0.get("url",""),引文核對=e0.get("quote_check","")))
o=pd.DataFrame(rows); o.to_csv("台股_公司關聯_永豐開放資料.csv",index=False,encoding="utf-8-sig")
print(len(o),o.類型.value_counts().to_dict()); print(o.證據等級.value_counts().to_dict(),o.引文核對.value_counts().to_dict(),(o.出處網址=="").sum())
print(o.來源地區.value_counts().head(8).to_dict(),o.對象地區.value_counts().head(8).to_dict())
s=o[o.類型=="供應商→客戶"]; print("供應鏈 雙方皆台股",((s.來源代號!="")&(s.對象代號!="")).sum(),"涉及台股家數",len(set(s.來源代號)|set(s.對象代號))-1,"有比重",(s.比重!="").sum())
print(s[s.比重!=""].sample(8,random_state=2)[["來源","對象","說明","比重","出處發布者"]].to_string())
print(json.dumps([e for e in E_ if e.get("shares")][0]["shares"],ensure_ascii=False)[:300])
print(collections.Counter(s.出處發布者).most_common(12))
