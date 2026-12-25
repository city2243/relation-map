import pandas as pd,re
d=pd.read_pickle("finlab/important_info_announcement.pkl"); d["date"]=pd.to_datetime(d["date"],errors="coerce")
r=d[(d.date>="2024-01-01")&d.stock_id.str.fullmatch(r"\d{4}",na=False)].copy()
b=pd.read_csv("finlab/company_basic_info.csv",dtype=str)
full={re.sub(r"股份有限公司|\(股\)公司|（股）公司|有限公司","",str(n)).strip():s for n,s in zip(b["公司名稱"],b.stock_id)}
short=dict(zip(b["公司簡稱"],b.stock_id)); sid2n=dict(zip(b.stock_id,b["公司簡稱"]))
ITEM=r"(?:(?<=[^\d.,])|^)\d{1,2}\.\s*(?=[\u4e00-\u9fff（(])"
def items(t):
    parts=re.split(ITEM,t); out={}
    for p in parts:
        m=re.match(r"([^:：]{2,90})[:：](.*)",p,re.S)
        if m: out.setdefault(re.sub(r"\s+","",m.group(1)),re.sub(r"\s+"," ",m.group(2)).strip())
    return out
def pick(it,*keys):
    for k in keys:
        for lab,v in it.items():
            if lab.startswith(k) or k in lab[:14]: return v
    return ""
SKIP=re.compile(r"^(不適用|無|NA|N/A|略|－|-|否)[。.]?$")
FIN=re.compile(r"公開市場|集中交易市場|集中市場|證券商營業處所|櫃檯買賣|不特定|銀行|票券|保險|投信|基金|公債|債券|聯合授信|聯貸|證券股份|金控|信託|租賃")
CO=re.compile(r"[A-Za-z\u4e00-\u9fff][A-Za-z0-9\u4e00-\u9fff&.,'’\- ]{1,60}?(?:股份有限公司|有限公司|\(股\)公司|（股）公司|\(股\)|（股）|株式会社|株式會社|Inc\.?|Corp(?:oration)?\.?|Co\.,? ?Ltd\.?|Ltd\.?|LLC|L\.P\.|GmbH|B\.V\.|S\.A\.|Limited|Pte\.? ?Ltd\.?|AG|PLC|K\.K\.|Sdn\.? ?Bhd\.?)")
def names(cp):
    c=re.split(r"與(?:本)?公司(?:之)?關係|；與公司|，與公司|關係[:：]",cp)[0]
    c=re.sub(r"^\(?\d\)?\s*(?:交易相對人|契約相對人|交易對象|相對人)[:：]","",c); c=re.sub(r"(?:交易相對人|契約相對人|交易對象)[:：]","",c)
    f=[re.sub(r"^(及|與|和|、|，|,|\s|之股東|原告|被告|聲請人|[:：])+","",x).strip() for x in CO.findall(c)]
    f=[x for x in f if 2<len(x)<70]
    if not f and 1<len(c.strip())<=30: f=[c.strip(" 。.")]
    return list(dict.fromkeys(f))
def listed(n):
    k=re.sub(r"股份有限公司|\(股\)公司|（股）公司|\(股\)|（股）|有限公司","",n).strip()
    if k in full: return full[k]
    if k in short: return short[k]
    return ""
rows=[]
for x in r.itertuples():
    t=str(x.info or ""); ti=str(x.title or ""); it=items(t)
    obj=pick(it,"標的物之名稱"); cp=pick(it,"交易相對人","契約或承諾相對人","契約相對人","交易對象")
    relf=pick(it,"與公司關係","與公司之關係")
    isM=bool(re.search(r"合併|收購|股份轉換|併購|公開收購|分割",ti)); isL=bool(re.search(r"訴訟|仲裁|侵權|假處分|假扣押|專利",ti))
    if isM and not cp: cp=pick(it,"參與合併公司名稱","參與併購公司名稱","被收購公司名稱","公開收購人","被公開收購")
    if isL and not cp: cp=pick(it,"法律事件之當事人","當事人","相對人")
    if not cp or SKIP.match(cp[:6].strip()) : continue
    if isM: typ="併購/合併"
    elif isL: typ="訴訟"
    elif re.search(r"股權|股份|股票|普通股|特別股|增資|出資|持股|有價證券",obj) and not re.search(r"土地|建物|廠房|設備|工程|使用權|基金|債",obj): typ="取得股權" if "取得" in ti or "投資" in ti or "增資" in ti else "處分股權" if "處分" in ti else "股權交易"
    elif re.search(r"土地|不動產|建物|廠房|設備|工程|使用權資產|租賃|機器|合建|預售",ti+obj): continue
    elif re.search(r"契約|合約|合作|聯盟|授權|備忘錄|MOU|協議|代工|供貨|採購|訂單",ti): typ="契約/合作"
    else: continue
    if typ in("取得股權","處分股權","股權交易","契約/合作") and FIN.search(cp[:60]): continue
    relt=(cp+" "+relf)
    rp="子公司/集團內" if re.search(r"子公司|孫公司|母公司|100%|百分之百|同一集團|兄弟公司",relt) else "關係人" if re.search(r"關係人|關聯企業|實質關係",relt) and not re.search(r"非關係人|非為關係人|無關係|非屬關係人",relt) else "非關係人" if re.search(r"非關係人|無|非為|非屬",relt) else ""
    ns=names(cp)
    if typ=="訴訟": ns=[n for n in ns if "本公司" not in n and x.name not in n]
    for n in ns[:6]:
        if n in("本公司",) or re.search(r"^本公司|^該公司",n): continue
        s=listed(n)
        if s==x.stock_id: continue
        rows.append(dict(公司代號=x.stock_id,公司=x.name,日期=str(x.date)[:10],類型=typ,相對人=n,相對人代號=s,相對人簡稱=sid2n.get(s,""),關係=rp,標的=obj[:150],標題=ti[:110],相對人原文=cp[:160],內文=re.sub(r"\s+"," ",t)[:700]))
o=pd.DataFrame(rows).drop_duplicates(["公司代號","日期","類型","相對人"])
o.to_pickle("tw_mi.pkl"); print(len(o),o.公司代號.nunique()); print(o.類型.value_counts().to_dict()); print(o.關係.value_counts().to_dict()); print("相對人為上市櫃",(o.相對人代號!="").sum())
pd.set_option("display.width",250,"display.max_colwidth",60)
print(o.sample(25,random_state=5)[["公司","日期","類型","相對人","相對人簡稱","關係","標的"]].to_string())
