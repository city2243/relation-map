import csv,glob,os,re
exec(open("to_csv.py").read().split("def load")[0])
O="/tmp/claude-0/s/701532693709/scratchpad/twopen/"
rules=[("持股逾10","high","列出大股東名稱(含法人),直接的持股關係;無持股比例"),("董監事持股餘額","high","董監姓名/法人董事與代表人,可建董監連結;關係人僅合計數,無姓名"),
("兼任及現職","high","董監現職/經歷自由文字含他公司名;兼任欄多數列為日期,需清理"),("重大訊息","high","僅當日公告;說明欄含具名背書保證/資金貸與/交易相對人,需解析"),
("董監選任候選人","medium","候選人姓名與當選;無所代表法人"),("裁罰","medium","事由自由文字偶有具名關係人/客戶"),("違反重訊","low","違規事由文字,少有對手方"),
("基本資料_營業","low","券商營業項目,僅券商"),("公司基本資料","medium","產業代碼、地址、統編、董座、會計師;無主要產品/營業項目/集團"),("月營收","medium","產業別;備註偶提子公司/併購,客戶多不具名"),
("經營權異動","medium","異動說明含具名取得者/法人董事"),("營業範圍","low","業務變更說明"),("興櫃推薦券商","low","公司-券商關係"),("發行","low","公司與承銷商/受託機構(銀行、券商)關係,非供應鏈"),("國際債券","low","公司與承銷商關係"),
("董事酬金","low","僅金額;可知是否領子公司外轉投資酬金,無對象名"),("ESG供應鏈","low","僅稽核家數/比例,無供應商名稱"),("ESG持股","low","只有 doc.twse.com.tw PDF 連結(未下載)"),
("承銷商","low","公司-承銷商"),("申請","low","公司-承銷商(上市本國檔欄名與內容錯位)"),("創櫃","low","僅代號名稱;Industry 欄實為日期"),("終止上市","low","僅下市清單"),("","low","持股/質權合規彙總,無對手方")]
with open(O+"00_檔案清單.csv","w",encoding="utf-8-sig",newline="") as out:
    w=csv.writer(out); w.writerow(["檔案","端點","筆數","欄位","資料日期(民國或西元原值)","用途","說明"])
    for (s,ep),name in M.items():
        f=O+("證交所_" if s=="twse" else "櫃買_")+name+".csv"
        if not os.path.exists(f): continue
        d=list(csv.reader(open(f,encoding="utf-8-sig"))); h=d[0]
        k=next((h.index(x) for x in ("出表日期","Date") if x in h),None)
        date=",".join(sorted({r[k] for r in d[1:]})[::max(1,len({r[k] for r in d[1:]})-1)]) if k is not None else "無出表日期欄"
        u,n=next((u,n) for key,u,n in rules if key in name)
        base="https://openapi.twse.com.tw/v1" if s=="twse" else "https://www.tpex.org.tw/openapi/v1"
        p=ep if ep.startswith(("mopsfin","t187","tpex","bond")) else ep
        if s=="twse": p=("/opendata/" if ep.startswith("t187") else "/company/")+ep
        else: p="/"+ep
        w.writerow([os.path.basename(f),base+p,len(d)-1,";".join(h),date,u,n])
