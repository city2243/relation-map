import pandas as pd,os,glob,hashlib
m=pd.read_pickle("master.pkl")
for f in glob.glob("總表_*.csv"): os.remove(f)
print(len(m)); print(m.關係大類.value_counts().to_dict()); print(m.證據等級.str[:1].value_counts().to_dict())
print(m.資料來源.map(lambda x:x.split(":")[0]).value_counts().to_dict())
tw=m[(m.A市場=="台")|(m.B市場=="台")]; cs=set(tw.A代號[tw.A市場=="台"])|set(tw.B代號[tw.B市場=="台"]); print("TW edges",len(tw),"TW cos",len(cs),"multi",(m.佐證來源數.astype(int)>1).sum())
sc=m[m.關係大類=="供應鏈"]; print("supply TW cos",len((set(sc.A代號[sc.A市場=="台"])|set(sc.B代號[sc.B市場=="台"]))))
groups={"1_供應鏈_客戶供應商":["供應鏈"],"2_股權_母子與持股":["股權","股權處分"],"3_董監關聯":["董監"],"4_競爭_合作_交易_訴訟_其他":None}
used=set(sum([v for v in groups.values() if v],[]))
out=[]
for g,v in groups.items():
    d=m[m.關係大類.isin(v)] if v else m[~m.關係大類.isin(used)]
    n=len(d); k=1
    while True:
        parts=[d.iloc[i*n//k:(i+1)*n//k] for i in range(k)]
        fs=[]
        for i,p in enumerate(parts):
            f=f"總表_{g}"+(f"_{i+1}" if k>1 else "")+".csv"; p.to_csv(f,index=False,encoding="utf-8-sig"); fs.append(f)
        if max(os.path.getsize(f) for f in fs)<5.5e6: break
        for f in fs: os.remove(f)
        k+=1
    out+=fs
for f in out+["台股_每家公司關聯摘要.csv","台股_競爭對手_IBKR全台股.csv","台股_題材產品地區_IBKR全台股.csv"]:
    print(f"sha256:{hashlib.sha256(open(f,'rb').read()).hexdigest()}:{os.path.abspath(f)}",os.path.getsize(f),sum(1 for _ in open(f))-1)
