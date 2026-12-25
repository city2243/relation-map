import json,csv,io,os,glob,collections
R="/tmp/claude-0/s/701532693709/scratchpad/twopen/raw/"; O="/tmp/claude-0/s/701532693709/scratchpad/twopen/"
M={}
def add(src,ep,name): M[(src,ep)]=name
for ep,n in [("t187ap02_L","上市_持股逾10%大股東"),("t187ap03_L","上市公司基本資料"),("t187ap03_P","公開發行公司基本資料"),("t187ap04_L","上市每日重大訊息"),
("t187ap05_L","上市月營收_產業別"),("t187ap05_P","公開發行月營收_產業別"),("t187ap08_L","上市董監持股不足法定成數"),("t187ap09_L","上市董監質權設定彙總"),("t187ap10_L","上市董監持股連續不足"),
("t187ap11_L","上市董監事持股餘額"),("t187ap11_P","公開發行董監事持股餘額"),("t187ap12_L","上市內部人持股轉讓日報"),("t187ap13_L","上市內部人持股未轉讓日報"),("t187ap22_L","上市金管會裁罰案件"),
("t187ap23_L","上市違反重訊申報規定"),("t187ap24_L","上市經營權異動"),("t187ap25_L","上市營業範圍重大變更"),("t187ap26_L","上市經營權異動停止買賣"),("t187ap27_L","上市經營權異動變更交易"),
("t187ap29_A_L","上市董事酬金"),("t187ap30_L","上市獨立董監兼任及現職經歷"),("t187ap34_L","上市董監選任候選人"),("t187ap46_L_13","上市ESG供應鏈管理"),("t187ap46_L_18","上市ESG持股及控制力"),
("t187ap18","證券商基本資料_營業項目"),("newlisting","最近上市公司_承銷商"),("suspendListingCsvAndHtml","終止上市公司"),("applylistingLocal","申請上市本國公司"),("applylistingForeign","申請第一上市外國公司")]: add("twse",ep,n)
for a,n in [("02_O","上櫃_持股逾10%大股東"),("03_O","上櫃公司基本資料"),("03_R","興櫃公司基本資料"),("04_O","上櫃每日重大訊息"),("05_O","上櫃月營收_產業別"),("08_O","上櫃董監持股不足法定成數"),
("09_O","上櫃董監質權設定彙總"),("10_O","上櫃董監持股連續不足"),("11_O","上櫃董監事持股餘額"),("11_R","興櫃董監事持股餘額"),("12_O","上櫃內部人持股轉讓日報"),("13_O","上櫃內部人持股未轉讓日報"),
("22_O","上櫃金管會裁罰案件"),("23_O","上櫃違反重訊申報規定"),("24_O","上櫃經營權異動"),("25_O","上櫃營業範圍重大變更"),("26_O","上櫃經營權異動停止買賣"),("27_O","上櫃經營權異動變更交易"),
("29_A_O","上櫃董事酬金"),("30_O","上櫃獨立董監兼任及現職經歷"),("34_O","上櫃董監選任候選人")]: add("tpex","mopsfin_t187ap"+a,n)
for ep,n in [("t187ap05_R","興櫃月營收_產業別"),("t187ap46_O_13","上櫃ESG供應鏈管理"),("tpex_gisa_company","創櫃板公司"),("tpex_esb_applicant_companies","申請上櫃公司_主辦承銷商"),("tpex_esb_recommended_dealer","興櫃推薦券商"),
("bond_ISSBD3_data","金融債發行_承銷受託"),("bond_ISSBD4_data","普通公司債發行_承銷受託擔保"),("bond_ISSBD5_data","轉換債發行_承銷受託擔保"),("bond_ISSBD6_data","海外轉換債發行"),("bond_ISSBD7_data","附認股權債發行"),
("bond_ISSBD8_data","海外附認股權債發行"),("bond_ISSBD9_data","海外普通債發行"),("bond_ISSBD10_data","本國發行人國際債券"),("tpex_international_bond_issue_org","國際債券_專業投資人"),("tpex_international_bond_issue_investor","國際債券_一般投資人")]: add("tpex",ep,n)
def load(s,ep): return json.load(open(f"{R}{s}__{ep}.json",encoding="utf-8-sig"))
ind={}
for s,a,b,ck,cc in [("twse","t187ap05_L","t187ap03_L","公司代號","公司代號"),("twse","t187ap05_P","t187ap03_P","公司代號","公司代號")]+[("tpex",x,y,"公司代號","SecuritiesCompanyCode") for x,y in [("mopsfin_t187ap05_O","mopsfin_t187ap03_O"),("t187ap05_R","mopsfin_t187ap03_R")]]:
    nm={r[ck]:r["產業別"] for r in load(s,a)}
    for r in load(s,b):
        c=r.get("產業別",r.get("SecuritiesIndustryCode"))
        if r[cc] in nm: ind.setdefault(c,collections.Counter())[nm[r[cc]]]+=1
ind={k:v.most_common(1)[0][0] for k,v in ind.items()}
for old in glob.glob(O+"*.csv"): os.remove(old)
def ser(rows,keys):
    b=io.StringIO(); w=csv.writer(b,lineterminator="\r\n"); w.writerow(keys); w.writerows(rows); return b.getvalue().encode("utf-8-sig")
for (s,ep),name in M.items():
    d=load(s,ep); keys=list(dict.fromkeys(k for r in d for k in r))
    idk={k for k in keys}
    real=[r for r in d if any(str(v).strip() for k,v in r.items() if k not in ("出表日期","Date"))]
    if "03_" in ep:
        for r in real: r["產業別名稱(推導)"]=ind.get(r.get("產業別",r.get("SecuritiesIndustryCode")),"")
        keys.append("產業別名稱(推導)")
    rows=[[r.get(k,"") for k in keys] for r in real]
    pref=("證交所_" if s=="twse" else "櫃買_")+name
    n=1
    while len(ser(rows,keys))/n>5.6e6: n+=1
    step=-(-len(rows)//n) or 1
    for i in range(n):
        fn=pref+(f"_part{i+1}" if n>1 else "")+".csv"
        open(O+fn,"wb").write(ser(rows[i*step:(i+1)*step],keys))
    dk=next((k for k in ("出表日期","Date") if k in keys),None)
    dates=sorted({r[dk] for r in d}) if dk else []
    extra=""
    if "資料年月" in keys: extra="資料年月="+",".join(sorted({r["資料年月"] for r in real})[:3])
    print(f"{s}|{ep}|{pref}|{n}part|{len(rows)}|{len(keys)}col|{dates[:1]}..{dates[-1:]}|{extra}|{max(os.path.getsize(f) for f in glob.glob(O+pref+'*.csv'))/1e6:.1f}MB")
