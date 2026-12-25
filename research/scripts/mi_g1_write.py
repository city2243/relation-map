import json, sys
SCR = "/tmp/claude-0/s/701532693709/scratchpad"
IN = f"{SCR}/mi_in/g1.jsonl"
OUT = f"{SCR}/mi_out/g1.jsonl"
RELS = {"investee","divested","share_seller","share_buyer","acquirer_of","acquired_by","merger_party","joint_venture_partner","contract_counterparty","litigation_counterparty"}
STATS = {"completed_or_decided","proposed","terminated","unknown"}

# id|target|relation|status|quote
ROWS = """
M0000|Cimpor Global Holdings B.V.|investee|proposed|公告董事會決議取得Cimpor Global Holdings B.V.股權
M0000|OYAK Capital Investments B.V.|share_seller|proposed|交易相對人：OYAK Capital Investments B.V.
M0018|街口金融科技股份有限公司|litigation_counterparty|completed_or_decided|本公司與街口金融科技股份有限公司間返還投資款等事件
M0036|台灣德亞瑪股份有限公司|investee|completed_or_decided|本公司取得台灣德亞瑪股份有限公司股權總金額
M0036|日本德山株式會社|share_seller|completed_or_decided|交易相對人:日本德山株式會社
M0054|台塑新智能科技股份有限公司|investee|completed_or_decided|增加投資台塑新智能科技股份有限公司
M0072|漢霖開發實業股份有限公司|investee|completed_or_decided|以新台幣132,300仟元取得漢霖開發實業股份有限公司
M0072|漢神資產管理股份有限公司|share_seller|completed_or_decided|漢神資產管理股份有限公司；關聯企業
M0090|聖赫精密股份有限公司|investee|completed_or_decided|公告本公司增加投資聖赫精密股份有限公司
M0108|威剛科技股份有限公司|acquired_by|proposed|公開收購人:威剛科技股份有限公司
M0126|長興光學材料（蘇州）有限公司|divested|completed_or_decided|出售長興光學材料（蘇州）有限公司100%股權
M0126|匯融科技產業園(蘇州)有限公司|share_buyer|completed_or_decided|匯融科技產業園(蘇州)有限公司
M0162|泛亞電子工業（無錫）有限公司|litigation_counterparty|unknown|本公司對泛亞電子工業（無錫）有限公司、南京創瑞豐系統集成有限公司及南京地升科技有限公司提出專利侵權訴訟
M0162|南京創瑞豐系統集成有限公司|litigation_counterparty|unknown|本公司對泛亞電子工業（無錫）有限公司、南京創瑞豐系統集成有限公司及南京地升科技有限公司提出專利侵權訴訟
M0162|南京地升科技有限公司|litigation_counterparty|unknown|本公司對泛亞電子工業（無錫）有限公司、南京創瑞豐系統集成有限公司及南京地升科技有限公司提出專利侵權訴訟
M0180|Broadway Industrial Group Limited|investee|completed_or_decided|Broadway Industrial Group Limited
M0198|聯詠科技股份有限公司|divested|completed_or_decided|公告本公司處分聯詠科技股份有限公司證券之相關資料
M0216|ZF Chassis Modules GmbH|investee|completed_or_decided|公告取得ZF Chassis Modules GmbH普通股及Class A特別股
M0216|ZF Friedrichshafen AG|share_seller|completed_or_decided|普通股：ZF Friedrichshafen AG
M0234|Phyn LLC|divested|completed_or_decided|代子公司Belkin Echo Holdings LLC公告處分Phyn LLC股權
M0234|Phyn Holdings, Inc.|share_buyer|completed_or_decided|Phyn Holdings, Inc.;無
M0252|Maxnerva Technology Services Limited|acquirer_of|proposed|公告進行公開要約收購Maxnerva Technology Services Limited股份
M0252|FSK Holdings Limited|share_seller|proposed|從FSK Holdings Limited及FDG Fund, L.P.取得
M0270|芝浦電子(Shibaura Electronics)|acquirer_of|completed_or_decided|公告本公司調整對日本上市公司芝浦電子(Shibaura Electronics)之收購價格與日期
M0288|Magnax BV|investee|proposed|公告董事會通過投資取得Magnax BV之股份
M0306|海悅建設股份有限公司|investee|completed_or_decided|公告本公司董事會決議現金增資海悅建設股份有限公司
M0324|RoboTemi Global Limited|investee|completed_or_decided|參與認購RoboTemi Global Limited之特別股
M0378|仲琦科技(越南)有限公司|divested|completed_or_decided|公告出售子公司仲琦科技(越南)有限公司100%股權
M0378|光寶科技股份有限公司|share_buyer|completed_or_decided|光寶科技股份有限公司；非屬關係人
M0396|Ayar Labs, Inc.|investee|completed_or_decided|Ayar Labs, Inc.；特別股
M0414|大聯大控股股份有限公司|acquired_by|proposed|對大聯大控股股份有限公司公開收購本公司普通股股份
M0450|PT Evergreen Shipping Agency Indonesia|investee|completed_or_decided|PT Evergreen Shipping Agency Indonesia普通股
M0450|Peony Investment S.A.|share_seller|completed_or_decided|Peony Investment S.A. (本公司之關係人)
M0486|三發地產股份有限公司|acquirer_of|completed_or_decided|本公司董事會通過公開收購三發地產股份有限公司普通股股份案
M0504|新榮能源科技股份有限公司|divested|completed_or_decided|新榮能源科技股份有限公司甲種特別股
M0504|誠新國際開發股份有限公司|share_buyer|completed_or_decided|交易相對人誠新國際開發股份有限公司
M0522|鑽石高新投資股份有限公司|investee|terminated|取消參與鑽石高新投資股份有限公司現金增資
M0540|21st Financial Technology Co., Ltd.|merger_party|completed_or_decided|因合併換為21st Financial Technology Co., Ltd.
M0558|Mosaic Energy Co., Ltd.|investee|completed_or_decided|取得Mosaic Energy Co., Ltd.之普通股
M0558|The Mosaic Group Inc.|share_seller|completed_or_decided|交易相對人：The Mosaic Group Inc.
M0576|京城商業銀行股份有限公司|acquirer_of|proposed|以股份轉換方式取得京城商業銀行股份有限公司100%股權
M0594|漢民測試系統股份有限公司|investee|completed_or_decided|取得漢民測試系統股份有限公司首次公開發行股票
M0612|來來超商股份有限公司|investee|completed_or_decided|收購來來超商股份有限公司100%股權
M0612|豐群投資控股股份有限公司|share_seller|completed_or_decided|豐群投資控股股份有限公司及來來百貨股份有限公司
M0612|來來百貨股份有限公司|share_seller|completed_or_decided|豐群投資控股股份有限公司及來來百貨股份有限公司
M0630|Solid Silicon Technology LLC dba Aragio Solution|investee|completed_or_decided|Solid Silicon Technology LLC dba Aragio Solution
M0648|遠傳電信股份有限公司|litigation_counterparty|completed_or_decided|遠傳電信股份有限公司(下稱遠傳)
M0684|進滿投資股份有限公司|acquired_by|proposed|對進滿投資股份有限公司、進富投資股份有限公司、璽富投資股份有限公司、楊清宗及魏碧素等五人公開收購
M0684|進富投資股份有限公司|acquired_by|proposed|對進滿投資股份有限公司、進富投資股份有限公司、璽富投資股份有限公司、楊清宗及魏碧素等五人公開收購
M0684|璽富投資股份有限公司|acquired_by|proposed|對進滿投資股份有限公司、進富投資股份有限公司、璽富投資股份有限公司、楊清宗及魏碧素等五人公開收購
M0702|力肯實業股份有限公司|acquirer_of|completed_or_decided|公告本公司公開收購力肯實業股份有限公司普通股之公開收購期間屆滿
M0720|FDK株式會社|acquirer_of|completed_or_decided|本公司公開收購日本上市公司FDK株式會社普通股股份
M0720|日本富士通株式會社|share_seller|completed_or_decided|日本富士通株式會社14,224,400股
M0738|Primelco System Device|investee|completed_or_decided|提高Primelco System Device及Primelco Visual Data收購案之股權收購比例
M0738|Primelco Visual Data|investee|completed_or_decided|提高Primelco System Device及Primelco Visual Data收購案之股權收購比例
M0756|碩正科技股份有限公司|divested|proposed|公告本公司董事會決議處分碩正科技股份有限公司普通股
M0774|Amobile Intelligent Corp. Ltd.|investee|proposed|Amobile Intelligent Corp. Ltd. 股票
M0774|康電投資發展有限公司|share_seller|proposed|交易相對人: 康電投資發展有限公司
M0792|Interplex Precision Global Holdings Pte. Ltd.|investee|completed_or_decided|由本公司取得Interplex Precision Global Holdings Pte. Ltd. 100%股權
M0792|Interplex Precision Technology (Hanoi) Co., Ltd.|investee|completed_or_decided|取得Interplex Precision Technology (Hanoi) Co., Ltd.
M0792|Interplex (Suzhou) Precision Engineering Ltd.|investee|completed_or_decided|Interplex (Suzhou) Precision Engineering Ltd.
M0792|Interplex China Holdings Pte Ltd.|investee|completed_or_decided|Interplex China Holdings Pte Ltd.
M0792|Huizhou Interplex Technology Ltd.|investee|completed_or_decided|與Huizhou Interplex Technology Ltd. 95.5%股權
M0792|Ionesco Bidco Pte. Ltd.|share_seller|completed_or_decided|交易相對人：Ionesco Bidco Pte. Ltd.
M0810|浙江榆陽電⼦股份有限公司|investee|proposed|收購浙江榆陽電⼦股份有限公司91.09%股權案
M0828|元隆電子股份有限公司|acquirer_of|completed_or_decided|被收購有價證券之公開發行公司名稱:元隆電子股份有限公司
M0846|賽生藥業控股有限公司|divested|completed_or_decided|公告本公司董事會決議參與賽生藥業控股有限公司股票收購
M0864|台灣微創醫療器材股份有限公司|investee|completed_or_decided|本公司參與認購台灣微創醫療器材股份有限公司私募普通股
M0882|ALPHA BRAVE COMPANY LIMITED|divested|completed_or_decided|代子公司ALPHA BRAVE INC.公告處分ALPHA BRAVE COMPANY LIMITED股權
M0900|DYNA Instruments GmbH|investee|proposed|公告收購DYNA Instruments GmbH案
M0918|佶恆實業股份有限公司|litigation_counterparty|unknown|原告:佶恆實業股份有限公司
M0936|鴻翊國際股份有限公司|investee|completed_or_decided|公告決議認購鴻翊國際股份有限公司私募普通股
M0954|強茂股份有限公司|litigation_counterparty|completed_or_decided|原告：強茂股份有限公司
M0990|龍佃海洋生物科技股份有限公司|investee|completed_or_decided|取得龍佃海洋生物科技股份有限公司百分之百股權
M1008|法國SEGNERE SAS|investee|completed_or_decided|法國SEGNERE SAS之100%股權
M1026|愷蘭電力股份有限公司|investee|completed_or_decided|愷蘭電力股份有限公司普通股
M1044|Presto Automation LLC|litigation_counterparty|completed_or_decided|聲請人：Presto Automation LLC
M1062|昊儒電業股份有限公司|investee|completed_or_decided|昊儒電業股份有限公司之股權
M1080|第一金投信|merger_party|proposed|以第一金投信股份作為轉讓對價合併
M1098|成都啟臣微電子股份有限公司|investee|completed_or_decided|代孫公司普誠科技(深圳)有限公司公告增加成都啟臣微電子股份有限公司股份之投資案
M1116|SUPERSIC (MALAYSIA) SDN. BHD.|investee|completed_or_decided|取得SUPERSIC (MALAYSIA) SDN. BHD.約5%股權
M1152|XCIP TECHNOLOGIES PTE. LTD.|investee|completed_or_decided|XCIP TECHNOLOGIES PTE. LTD. 合資公司股份
M1152|BROADCOM TECHNOLOGIES INC.|joint_venture_partner|completed_or_decided|BROADCOM TECHNOLOGIES INC.；與公司關係：無
M1170|Nera Telecommunications Ltd|investee|completed_or_decided|Nera Telecommunications Ltd普通股195,935,205股
M1170|Asia Systems Ltd.|share_seller|completed_or_decided|Asia Systems Ltd.;無
M1188|AOP Orphan Pharmaceuticals GmbH|litigation_counterparty|completed_or_decided|相對人：AOP Orphan Pharmaceuticals GmbH
M1206|Azurity Pharmaceuticals, Inc.|litigation_counterparty|unknown|被告- Azurity Pharmaceuticals, Inc.
M1224|先進光電科技股份有限公司|litigation_counterparty|terminated|原告：先進光電科技股份有限公司
M1242|AJM Pharma|contract_counterparty|terminated|解除與巴基斯坦AJM Pharma簽署之「LT1001巴基斯坦專屬授權合約」
M1260|VARLINK LIMITED|investee|completed_or_decided|公告本公司董事會決議通過收購VARLINK LIMITED 100%股權。
M1278|伯鑫工具公司|acquirer_of|completed_or_decided|公告董事會決議公開收購伯鑫工具公司普通股股份
M1296|金麗科技股份有限公司|investee|completed_or_decided|參與認購金麗科技股份有限公司以私募方式辦理現金增資發行普通股
M1314|承傑有限公司|litigation_counterparty|completed_or_decided|上訴人：承傑有限公司(下稱承傑公司)
M1350|Lumiode Inc.|investee|proposed|董事會決議通過以現金收購Lumiode Inc.之100%股權案
M1404|超恩股份有限公司|acquired_by|proposed|公開收購人:超恩股份有限公司
M1422|梭特科技股份有限公司|investee|completed_or_decided|梭特科技股份有限公司私募普通股
M1440|富鴻網股份有限公司|litigation_counterparty|completed_or_decided|被告:富鴻網股份有限公司(下稱富鴻網公司)
M1458|新特系統股份有限公司|investee|completed_or_decided|公告本公司董事會決議通過擬參與新特系統股份有限公司現金增資認購案
M1476|Superhero Patterns, Inc.|investee|completed_or_decided|投資子公司Superhero Patterns, Inc.(補充完成投資之資訊)
M1494|全宇昕科技股份有限公司|acquirer_of|proposed|本公司董事會決議通過公開收購全宇昕科技股份有限公司普通股股份
M1512|ANJET Corporation|investee|completed_or_decided|公告董事會決議認購 ANJET Corporation股權
M1530|高峰生物科技(股)公司|investee|completed_or_decided|公告本公司董事會決議取得高峰生物科技(股)公司普通股
M1530|紳豐有限公司|share_seller|completed_or_decided|交易相對人：紳豐有限公司、顧安工程顧問(股)公司、高端國際顧問有限公司、基能國際有限公司
M1530|顧安工程顧問(股)公司|share_seller|completed_or_decided|交易相對人：紳豐有限公司、顧安工程顧問(股)公司、高端國際顧問有限公司、基能國際有限公司
M1530|高端國際顧問有限公司|share_seller|completed_or_decided|交易相對人：紳豐有限公司、顧安工程顧問(股)公司、高端國際顧問有限公司、基能國際有限公司
M1530|基能國際有限公司|share_seller|completed_or_decided|交易相對人：紳豐有限公司、顧安工程顧問(股)公司、高端國際顧問有限公司、基能國際有限公司
M1548|弋果文化事業股份有限公司|investee|completed_or_decided|本公司董事會決議通過取得弋果文化事業股份有限公司48.32%股權
M1548|迪密特投資股份有限公司|share_seller|completed_or_decided|迪密特投資股份有限公司、PERSEVERING INVESTMENT LTD、鉅曜投資有限公司、颶風投資有限公司
M1548|PERSEVERING INVESTMENT LTD|share_seller|completed_or_decided|迪密特投資股份有限公司、PERSEVERING INVESTMENT LTD、鉅曜投資有限公司、颶風投資有限公司
M1548|鉅曜投資有限公司|share_seller|completed_or_decided|迪密特投資股份有限公司、PERSEVERING INVESTMENT LTD、鉅曜投資有限公司、颶風投資有限公司
M1548|颶風投資有限公司|share_seller|completed_or_decided|迪密特投資股份有限公司、PERSEVERING INVESTMENT LTD、鉅曜投資有限公司、颶風投資有限公司
M1566|全球數位媒體股份有限公司|litigation_counterparty|unknown|債權人 全球數位媒體股份有限公司
M1584|JIA HUA COMPANY LIMITED|investee|completed_or_decided|越南JIA HUA COMPANY LIMITED (嘉華責任有限公司，以下簡稱嘉華公司)
M1584|JIA HUA TIEN GIANG COMPANY LIMITED|investee|completed_or_decided|越南JIA HUA TIEN GIANG COMPANY LIMITED (嘉華前江責任有限公司，以下簡稱嘉華前江公司)
"""

recs = {}
for line in open(IN, encoding="utf-8"):
    line = line.strip()
    if not line: continue
    r = json.loads(line)
    recs[r["id"]] = r

out, errs, seen = [], [], set()
for ln in ROWS.strip().splitlines():
    parts = ln.split("|")
    if len(parts) != 5:
        errs.append(("BADLINE", ln)); continue
    rid, target, rel, st, quote = parts
    if rid not in recs: errs.append(("NOID", rid)); continue
    r = recs[rid]
    if rel not in RELS: errs.append(("BADREL", rid, rel)); continue
    if st not in STATS: errs.append(("BADSTAT", rid, st)); continue
    if target not in quote: errs.append(("TARGET_NOT_IN_QUOTE", rid, target)); continue
    if len(quote) > 200: errs.append(("TOOLONG", rid)); continue
    if not (quote in r["title"] or quote in r["text"]): errs.append(("QUOTE_NOT_SUBSTR", rid, target, quote)); continue
    key = (rid, target, rel)
    if key in seen: errs.append(("DUP", key)); continue
    seen.add(key)
    out.append({"id": rid, "target": target, "relation": rel, "status": st, "quote": quote})

for e in errs: print("ERR", e)
print("rows_ok", len(out), "errs", len(errs))
if not errs:
    with open(OUT, "w", encoding="utf-8") as f:
        for o in out: f.write(json.dumps(o, ensure_ascii=False) + "\n")
    withrows = {o["id"] for o in out}
    zero = sorted(set(recs) - withrows)
    print("input_records", len(recs), "records_with_rows", len(withrows), "zero_row_records", len(zero), zero)
