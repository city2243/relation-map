import json,glob,re,pandas as pd,unicodedata
from collections import Counter
src={r["id"]:r for r in json.load(open("mi_in/all.json"))}
tail={r["id"]:r for r in json.load(open("mi2_in/all.json"))}
ok=[];bad=Counter();seen=set()
def load(pat,getsrc,rnd):
    for f in sorted(glob.glob(pat)):
        for l in open(f):
            l=l.strip()
            if not l: continue
            try: r=json.loads(l)
            except: bad[rnd+"json"]+=1; continue
            s=src.get(r.get("id")); tx=getsrc(r.get("id"))
            if not s or tx is None: bad[rnd+"id"]+=1; continue
            q=r.get("quote","");t=r.get("target","")
            if not q or (q not in s["title"] and q not in tx): bad[rnd+"quote"]+=1; continue
            if not t or t not in q: bad[rnd+"target"]+=1; continue
            k=(r["id"],unicodedata.normalize("NFKC",t),r["relation"])
            if k in seen: bad[rnd+"dup"]+=1; continue
            seen.add(k); ok.append(r|{"stock_id":s["stock_id"],"company":s["company"],"date":s["date"],"title":s["title"],"rnd":rnd})
load("mi_out/g*.jsonl",lambda i:src[i]["text"][:800] if i in src else None,"一")
n1=len(ok)
load("mi2_out/g*.jsonl",lambda i:tail[i]["text"] if i in tail else None,"二")
print("round1",n1,"round2",len(ok)-n1,dict(bad))
b=pd.read_csv("finlab/company_basic_info.csv",dtype=str)
strip=lambda n:re.sub(r"股份有限公司|\(股\)公司|（股）公司|\(股\)|（股）|有限公司|公司$","",n).strip()
full={strip(str(n)):s for n,s in zip(b["公司名稱"],b.stock_id)}; short=dict(zip(b["公司簡稱"],b.stock_id)); sid2n=dict(zip(b.stock_id,b["公司簡稱"]))
listed=lambda n:full.get(strip(n)) or short.get(strip(n)) or ""
REL={"investee":"投資/入股","divested":"處分持股","share_seller":"股權賣方","share_buyer":"股權買方","acquirer_of":"收購","acquired_by":"被收購","merger_party":"合併/股份轉換","joint_venture_partner":"合資夥伴","contract_counterparty":"契約/合作","litigation_counterparty":"訴訟"}
ST={"completed_or_decided":"已決議或完成","proposed":"擬議","terminated":"已終止","unknown":"不明"}
rows=[]
for r in ok:
    t=unicodedata.normalize("NFKC",r["target"]).strip(); rel=r["relation"]; q=r["quote"]; ti=r["title"]; note=[]
    if re.search(r"證券交易所|集中保管|櫃檯買賣中心|投資人保護中心|會計師事務所|估價師|鑑價|律師事務所|證券股份有限公司$",t): continue
    if "Jabbly" in t: continue
    cat=REL.get(rel,rel); st=ST.get(r.get("status"),"不明")
    if rel=="litigation_counterparty" and not re.search(r"判決|和解|撤回|駁回|確定|裁定",q+ti): st="不明"
    if re.search(r"股份轉換",ti) and rel in("acquirer_of","acquired_by","divested","investee","merger_party"): cat="合併/股份轉換"
    if re.search(r"營業讓與|受讓.*營業|業務.*(收購|讓與|受讓)|資產.*(收購|受讓)|事業部",ti+q) and rel in("acquirer_of","investee","divested"): cat="資產/業務收購"
    if rel in("investee","acquirer_of") and re.search(r"子公司|孫公司",q) and re.search(r"增資|現金增資|注資",q+ti): cat="集團內增資"; note.append("對象疑為自家子公司")
    if "視航" in t: note.append("疑為公告筆誤(睛航)")
    if t!=r["target"]: note.append("名稱已正規化")
    s=listed(t)
    if s==r["stock_id"]: continue
    rows.append(dict(公司代號=r["stock_id"],公司=r["company"],日期=r["date"],類別=cat,對象=t,對象代號=s,對象簡稱=sid2n.get(s,""),狀態=st,原句=q,公告標題=ti,備註="；".join(note),來源段落="公告前段" if r["rnd"]=="一" else "公告後段(補跑)"))
o=pd.DataFrame(rows).drop_duplicates(["公司代號","日期","類別","對象"]).sort_values(["公司代號","日期"])
o.to_csv("台股_重大訊息_公司關聯_2024起.csv",index=False,encoding="utf-8-sig")
print(len(o),o.公司代號.nunique()); print(o.類別.value_counts().to_dict()); print(o.來源段落.value_counts().to_dict()); print("對象為上市櫃",(o.對象代號!="").sum())
n=o[o.來源段落!="公告前段"]; print(n.類別.value_counts().to_dict()); print("補跑中對象為上市櫃",(n.對象代號!="").sum())
print(n.sample(22,random_state=4)[["公司","類別","對象","狀態"]].to_string())
