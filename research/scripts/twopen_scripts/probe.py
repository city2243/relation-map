import json,re,glob,os,collections
def L(n):
    try: return json.load(open(n,encoding="utf-8-sig"))
    except Exception as e: return []
print(list(L("twse__t187ap07_L_ci.json")[0].keys()))
for f in ["twse__t187ap30_L.json","tpex__mopsfin_t187ap30_O.json"]:
    d=L(f); k="目前兼任其他公司名稱"
    nz=[r for r in d if r[k].strip() not in ("","無","-","不適用")]
    print(f,len(d),"nonempty 兼任",len(nz),"cos",len({r.get("公司代號",r.get("SecuritiesCompanyCode")) for r in nz}),"cur job",sum(bool(r["主要現職"].strip()) for r in d))
    for r in nz[:3]: print(json.dumps(r,ensure_ascii=False)[:500])
for f in ["twse__t187ap04_L.json","tpex__mopsfin_t187ap04_O.json","twse__t187ap05_L.json","tpex__mopsfin_t187ap05_O.json"]:
    d=L(f); c=collections.Counter(); ex={}
    for r in d:
        s=json.dumps(r,ensure_ascii=False)
        for w in ["背書保證","資金貸與","關係人","大陸投資","客戶","供應商","併購","合併","子公司","取得","轉投資"]:
            if w in s: c[w]+=1; ex.setdefault(w,(r.get("公司名稱") or r.get("CompanyName"),r.get("主旨 ") or r.get("主旨") or r.get("備註")))
    print(f,len(d),dict(c))
    for w in ["客戶","供應商","背書保證","資金貸與"]:
        if w in ex: print("  ",w,str(ex[w])[:200])
for f in ["twse__t187ap34_L.json"]:
    d=L(f); print("cands",sum(bool(r["候選人姓名"].strip()) for r in d), [r for r in d if r["候選人姓名"].strip()][:1])
print({r["種類"] for r in L("twse__t187ap38_L.json")})
for f in ["tpex__tpex_gisa_company.json"]: print(L(f)[:2])
for f in ["twse__t187ap46_L_18.json","twse__t187ap46_L_13.json"]:
    d=L(f); k=list(d[0].keys())[4]; print(f,collections.Counter(r[k][:25] for r in d).most_common(5))
