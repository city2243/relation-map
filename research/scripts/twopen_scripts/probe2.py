import json,re,collections
def L(n): return json.load(open(n,encoding="utf-8-sig"))
for f in ["twse__t187ap30_L.json","tpex__mopsfin_t187ap30_O.json"]:
    d=L(f); k="目前兼任其他公司名稱"
    v=[r[k].strip() for r in d if r[k].strip() not in ("","無","-","不適用")]
    dig=sum(bool(re.fullmatch(r"[\d/.\-]+",x)) for x in v)
    print(f,"filled",len(v),"date-like",dig,"names",len(v)-dig,"distinct",len({x for x in v if not re.fullmatch(r"[\d/.\-]+",x)}), "cos",len({r.get("公司代號",r.get("SecuritiesCompanyCode")) for r in d if r[k].strip() and not re.fullmatch(r"[\d/.\-]+",r[k].strip()) and r[k].strip() not in("無","-","不適用")}))
    print(" date rows sample", [ {a:b for a,b in r.items() if b} for r in d if re.fullmatch(r"\d{8}",r[k].strip())][:1])
for f in ["twse__t187ap04_L.json","tpex__mopsfin_t187ap04_O.json"]:
    d=L(f)
    def body(r): return r["說明"]
    print(f,{r.get("出表日期",r.get("Date")) for r in d},{r["發言日期"] for r in d},"相對人",sum("相對人" in body(r) for r in d),"與公司之關係",sum("之關係" in body(r) for r in d))
    for pat in ["客戶","背書保證之","貸與對象|接受資金貸與"]:
        for r in d:
            m=re.search(pat,body(r))
            if m: print("  --",r.get("公司名稱",r.get("CompanyName")),body(r)[max(0,m.start()-100):m.start()+200].replace("\n"," ")); break
