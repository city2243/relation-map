import pandas as pd,re,glob,json,os,unicodedata
R=lambda f,**k:pd.read_csv(f,dtype=str,**k).fillna("")
b=R("finlab/company_basic_info.csv")
nz=lambda s:unicodedata.normalize("NFKC",str(s)).strip()
strip=lambda n:re.sub(r"股份有限公司|\(股\)公司|\(股\)|有限公司|公司$","",nz(n)).strip()
TWN={};TWS=dict(zip(b.stock_id,b["公司簡稱"]))
for _,r in b.iterrows():
    for n in (strip(r["公司名稱"]),nz(r["公司簡稱"])):
        if len(n)>=2: TWN.setdefault(n,r.stock_id)
EN={}
for _,r in b.iterrows():
    e=re.sub(r"[^a-z0-9]","",r["英文簡稱"].lower())
    if len(e)>=5: EN.setdefault(e,r.stock_id)
def twcode(n):
    k=strip(n)
    if k in TWN: return TWN[k]
    e=re.sub(r"[^a-z0-9]","",re.sub(r"(?i)\b(co|ltd|inc|corp|corporation|company|limited|the)\b\.?","",nz(n)).lower())
    return EN.get(e,"")
rows=[]
def add(A,Ac,Am,B,Bc,Bm,cat,sub,sem,disc,share="",amt="",per="",lvl="",src="",ev="",url="",st=""):
    A,B=nz(A),nz(B)
    if not A or not B or A==B: return
    rows.append(dict(A端=A,A代號=Ac,A市場=Am,B端=B,B代號=Bc,B市場=Bm,關係大類=cat,關係細類=sub,方向語意=sem,揭露方=disc,比重=share,金額=amt,期間=per,證據等級=lvl,資料來源=src,依據=str(ev)[:300],來源網址=url,狀態=st))
mk=lambda c:"台" if c else ""
# 1 US filings
u=R("美股_公司關聯表_166家.csv")
SUP={"customer","distributor","licensee"};BUY={"supplier","foundry","assembly_test_packaging","contract_manufacturer","component_supplier","licensor"}
for _,r in u.iterrows():
    f=r["來源公司"];t=r["對象(歸併)"] or r["對象"];tc=r["台股代號"];tm={"台灣":"台","日本":"日"}.get(r["對象市場"],"");k=r["關係類型"];c=r["類別"]
    L="A 官方申報原文";S="SEC年報文字";a=dict(per=r["期間"],lvl=L,src=S,ev=r["原句"],url=r["來源網址"],st=r["狀態"])
    if c=="供應鏈":
        if r["方向"]=="filer_sells_to" or k in SUP: add(f,f,"美",t,tc,tm,"供應鏈",k,"A供貨給B",f,**a)
        else: add(t,tc,tm,f,f,"美","供應鏈",k,"A供貨給B",f,**a)
    elif c=="股權併購":
        if r["方向"]=="owned_by" or k=="acquired_by": add(t,tc,tm,f,f,"美","股權",k,"A持有或收購B",f,**a)
        elif k=="joint_venture": add(f,f,"美",t,tc,tm,"股權",k,"A與B合資",f,**a)
        else: add(f,f,"美",t,tc,tm,"股權",k,"A持有或收購B",f,**a)
    else: add(f,f,"美",t,tc,tm,{"競爭":"競爭","合作":"合作","訴訟":"訴訟","融資":"融資","董事兼任":"董監","其他":"其他"}[c],k,"A與B"+c,f,**a)
# 2 US concentration
for _,r in R("美股_客戶供應商集中度_結構化數字.csv").iterrows():
    if r["具名"]!="True": continue
    f=r["來源公司"];t=r["對象"];tc=twcode(t);a=dict(share=r["比重%"]+"% "+r["基準"],per=r["期間末"],lvl="A 官方申報結構化數字",src="SEC年報XBRL",url=r["來源網址"])
    if "供應" in r["性質"]: add(t,tc,mk(tc),f,f,"美","供應鏈","supplier","A供貨給B",f,**a)
    else: add(f,f,"美",t,tc,mk(tc),"供應鏈","customer","A供貨給B",f,**a)
# 3 US subs
for _,r in R("美股公司_在台日的子公司.csv").iterrows(): add(r["母公司"],r["母公司"],"美",r["子公司"],"",r["市場"][:1],"股權","subsidiary","A持有或收購B",r["母公司"],per=r["年報期間"],lvl="A 官方申報附件",src="SEC年報子公司清單",ev=r["原始列"],url=r["來源網址"])
# 4 FinLab
for _,r in R("台股_公司關聯表_FinLab.csv").iterrows():
    a=dict(share=r["持股比例"],per=r["資料日"],lvl="A 官方申報資料",src="FinLab:"+r["資料表"],ev=(r["地區"]+" "+r["說明"]).strip())
    if r["關係類型"]=="法人董監/大股東": add(r["對象"],r["對象代號"],mk(r["對象代號"]),r["來源公司"],r["來源代號"],"台","股權","法人董監/大股東","A持有或收購B",r["來源公司"],**a)
    else: add(r["來源公司"],r["來源代號"],"台",r["對象"],r["對象代號"],mk(r["對象代號"]),"股權",r["關係類型"],"A持有或收購B",r["來源公司"],**a)
# 5 MI
MI={"投資/入股":("股權",0),"收購":("股權",0),"集團內增資":("股權",0),"處分持股":("股權處分",0),"被收購":("股權",1),"股權賣方":("交易對手",0),"股權買方":("交易對手",0),"合併/股份轉換":("股權",0),"合資夥伴":("股權",0),"契約/合作":("合作",0),"訴訟":("訴訟",0),"資產/業務收購":("交易對手",0)}
for _,r in R("台股_重大訊息_公司關聯_2024起.csv").iterrows():
    c,rev=MI.get(r["類別"],("其他",0));f=r["公司"];fc=r["公司代號"];t=r["對象"];tc=r["對象代號"]
    sem={"股權":"A持有或收購B","股權處分":"A處分B持股","交易對手":"A與B股權或資產交易","合作":"A與B合作","訴訟":"A與B訴訟"}.get(c,"")
    if r["類別"] in("合併/股份轉換",): sem="A與B合併或股份轉換"
    if r["類別"]=="合資夥伴": sem="A與B合資"
    a=dict(per=r["日期"],lvl="A 官方重大訊息",src="FinLab重大訊息",ev=r["原句"],st=r["狀態"])
    if rev: add(t,tc,mk(tc),f,fc,"台",c,r["類別"],sem,f,**a)
    else: add(f,fc,"台",t,tc,mk(tc),c,r["類別"],sem,f,**a)
# 6 Sinotrade
SM={"tw":"台","jp":"日","us":"美","cn":"中","hk":"港","kr":"韓","eu":"歐","org":""}
for f in glob.glob("台股_永豐開放資料_*.csv"):
    for _,r in R(f).iterrows():
        t=r["類型"];c,sem={"供應商→客戶":("供應鏈","A供貨給B"),"母子公司":("股權","A持有或收購B"),"交易/併購":("交易對手","A與B股權或資產交易"),"合作":("合作","A與B合作"),"競爭":("競爭","A與B競爭")}[t]
        A,Ac,Am,B,Bc,Bm=r["來源"],r["來源代號"],SM.get(r["來源地區"],""),r["對象"],r["對象代號"],SM.get(r["對象地區"],"")
        if t=="母子公司": A,Ac,Am,B,Bc,Bm=B,Bc,Bm,A,Ac,Am   # 永豐: src=子公司, dst=母公司
        add(A,Ac,Am,B,Bc,Bm,c,r["說明"][:60],sem,"",share=r["比重"],amt=r["金額"],per=r["資料時點"],lvl="C 第三方AI整理("+r["證據等級"]+",引文"+r["引文核對"]+")",src="永豐shioaji-data",ev=r["出處發布者"]+"｜"+r["出處標題"],url=r["出處網址"])
# 7 Japan
jc=R("jp/company_main_customers.csv"); jc=jc[jc.period_end==jc.groupby("edinet_code").period_end.transform("max")]
for _,r in jc.iterrows():
    tc=twcode(r.customer_name); add(r.filer_name,r.securities_code[:4],"日",r.customer_name,tc,mk(tc),"供應鏈","主要客戶","A供貨給B",r.filer_name,share=r.reported_revenue_ratio,amt=r.revenue,per=r.period_end,lvl="A 官方申報(程式解析)",src="EDINET有報:主要客戶",ev=r.segment_name,url=r.source_url)
for _,r in R("日股_與台灣有關的關聯_篩選.csv").iterrows():
    if r["類型"]=="主要客戶": continue
    tc=twcode(r["對象"]);a=dict(share=r["比重"],per=r["期間末"],lvl="A 官方申報(程式解析)",src="EDINET有報:"+r["類型"],ev=r["說明"],url=r["來源網址"])
    if r["類型"]=="大股東為台灣相關": add(r["對象"],tc,mk(tc) or "台",r["日本公司"],r["證券代號"][:4],"日","股權","大股東","A持有或收購B",r["日本公司"],**a)
    else: add(r["日本公司"],r["證券代號"][:4],"日",r["對象"],tc,mk(tc) or "台","股權",r["類型"],"A持有或收購B",r["日本公司"],**a)
# optional later sources
for f in glob.glob("extra_edges_*.csv"):
    for _,r in R(f).iterrows(): add(**{k:r.get(k,"") for k in ["A","Ac","Am","B","Bc","Bm","cat","sub","sem","disc","share","amt","per","lvl","src","ev","url","st"]})
m=pd.DataFrame(rows)
# fill TW codes by name where missing
for s in "AB":
    q=(m[s+"代號"]=="")&(m[s+"市場"].isin(["","台"]))
    m.loc[q,s+"代號"]=m.loc[q,s+"端"].map(twcode); m.loc[(m[s+"代號"]!="")&(m[s+"市場"]==""),s+"市場"]=m[s+"代號"].map(lambda c:"台" if c in TWS else "")
m["A簡稱"]=m["A代號"].map(TWS).fillna("");m["B簡稱"]=m["B代號"].map(TWS).fillna("")
key=lambda r:(r["A代號"] or r["A端"].lower(),r["B代號"] or r["B端"].lower(),r["關係大類"])
m["_k"]=m.apply(key,axis=1); g=m.groupby("_k"); m["佐證來源數"]=g["資料來源"].transform(lambda s:s.map(lambda x:x.split(":")[0]).nunique())
m=m.drop(columns="_k").sort_values(["A市場","A代號","關係大類","B端"])
m.to_pickle("master.pkl")
print(len(m)); print(m.關係大類.value_counts().to_dict()); print(m.資料來源.map(lambda x:x.split(":")[0]).value_counts().to_dict()); print("多來源佐證",(m.佐證來源數>1).sum())
tw=m[(m["A市場"]=="台")|(m["B市場"]=="台")]; print("涉及台股",len(tw),"台股家數",len((set(tw["A代號"])|set(tw["B代號"]))&set(TWS)))
s=m[m.關係大類=="供應鏈"]; print("供應鏈",len(s),"涉台",((s["A代號"].isin(TWS))|(s["B代號"].isin(TWS))).sum(),"台股家數",len((set(s["A代號"])|set(s["B代號"]))&set(TWS)))
