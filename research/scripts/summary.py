import pandas as pd,json
m=pd.read_pickle("master.pkl"); b=pd.read_csv("finlab/company_basic_info.csv",dtype=str).fillna("")
ch=pd.read_csv("台股_產業鏈上中下游位置_櫃買平台.csv",dtype=str).fillna(""); ch=ch[ch.公司代號!=""]
pos=ch.groupby("公司代號").apply(lambda d:"；".join(dict.fromkeys(d.產業鏈+"-"+d.上中下游+"-"+d.環節)),include_groups=False).to_dict()
rank={"A":0,"B":1,"C":2,"D":3}
def lst(d,col,ccol,n=15):
    d=d.assign(_r=d.證據等級.str[:1].map(rank).fillna(9)).sort_values(["_r"]); d=d.assign(_k=d[ccol].where(d[ccol]!="",d[col].str.lower().str.replace(r"[^0-9a-z一-鿿]","",regex=True))).drop_duplicates("_k")
    out=[]
    for _,r in d.head(n).iterrows(): out.append(r[col]+(f"({r[ccol]})" if r[ccol] else "")+(f"[{r['比重']}]" if r["比重"] else "")+"〔"+r.證據等級[:1]+"〕")
    return "、".join(out)+(f" …等{d[col].nunique()}家" if d[col].nunique()>n else "")
rows=[]
A=m.groupby("A代號");B=m.groupby("B代號")
for _,r in b.iterrows():
    s=r.stock_id; a=A.get_group(s) if s in A.groups else m.iloc[0:0]; z=B.get_group(s) if s in B.groups else m.iloc[0:0]
    sc=lambda d,c:d[d.關係大類==c]
    und=pd.concat([a.rename(columns={"B端":"對","B代號":"對碼"}),z.rename(columns={"A端":"對","A代號":"對碼"})])
    rows.append(dict(代號=s,簡稱=r["公司簡稱"],市場別=r["市場別"],產業類別=r["產業類別"],產業鏈位置=pos.get(s,""),
        客戶=lst(sc(a,"供應鏈"),"B端","B代號"),供應商=lst(sc(z,"供應鏈"),"A端","A代號"),
        母公司與大股東=lst(sc(z,"股權"),"A端","A代號",10),子公司與轉投資=lst(sc(a,"股權"),"B端","B代號",10),
        競爭對手=lst(sc(und,"競爭"),"對","對碼"),合作夥伴=lst(sc(und,"合作"),"對","對碼",10),共同董監=lst(sc(und,"董監"),"對","對碼",10),
        交易與併購對象=lst(und[und.關係大類.isin(["交易對手","股權處分"])],"對","對碼",8),訴訟對象=lst(sc(und,"訴訟"),"對","對碼",6),
        關聯筆數=len(a)+len(z),供應鏈筆數=len(sc(a,"供應鏈"))+len(sc(z,"供應鏈")),來源數=pd.concat([a,z]).資料來源.map(lambda x:x.split(":")[0]).nunique()))
o=pd.DataFrame(rows); o.to_csv("台股_每家公司關聯摘要.csv",index=False,encoding="utf-8-sig")
print(len(o),(o.關聯筆數>0).sum(),(o.客戶!="").sum(),(o.供應商!="").sum(),(o.競爭對手!="").sum(),((o.客戶=="")&(o.供應商=="")).sum())
print(o[o.代號=="3037"].iloc[0].to_dict())
