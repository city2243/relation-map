import json, sys

IN = "/tmp/claude-0/s/701532693709/scratchpad/mi_in/g18.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi_out/g18.jsonl"
RELS = {"investee","divested","share_seller","share_buyer","acquirer_of","acquired_by",
        "merger_party","joint_venture_partner","contract_counterparty","litigation_counterparty"}
STATS = {"completed_or_decided","proposed","terminated","unknown"}

CD, PR, TM, UK = "completed_or_decided", "proposed", "terminated", "unknown"
# (id, target, relation, status, quote)
ROWS = [
("M0017","街口金融科技股份有限公司","litigation_counterparty",CD,"被告：街口金融科技股份有限公司"),
("M0035","台塑德山精密化學股份有限公司","investee",CD,"交易相對人：台塑德山精密化學股份有限公司"),
("M0053","台塑眾樹公司","investee",CD,"代子公司台塑生醫公司公告投資台塑眾樹公司"),
("M0071","嘉鑲開發建築股份有限公司","divested",CD,"公告本公司董事會通過處分嘉鑲開發建築股份有限公司普通股"),
("M0089","Dynaciate Engineering Sdn. Bhd.","investee",CD,"Dynaciate Engineering Sdn. Bhd.普通股"),
("M0107","LCTec GmbH","litigation_counterparty",CD,"聲請人：LCTec GmbH"),
("M0125","恒亞電工(昆山)有限公司","divested",CD,"本公司董事會通過處分恒亞電工(昆山)有限公司100%股權"),
("M0125","江蘇澎輝供應鏈管理有限公司","share_buyer",CD,"江蘇澎輝供應鏈管理有限公司"),
("M0143","Solaxa, Inc.","contract_counterparty",CD,"交易對象：Solaxa, Inc."),
("M0161","新源鑫工業有限公司","investee",CD,"新源鑫工業有限公司出資額及普通股股票"),
("M0179","Broadway Industrial Group Limited","investee",CD,"Broadway Industrial Group Limited"),
("M0197","聯詠科技股份有限公司","divested",CD,"公告本公司處分聯詠科技股份有限公司證券之相關資料"),
("M0233","Foxconn II Factories,LLC","investee",CD,"Foxconn II Factories,LLC之股權"),
("M0251","Maxnerva Technology Services Limited","investee",CD,"取得Maxnerva Technology Services Limited股份"),
("M0251","FSK HOLDINGS LIMITED","share_seller",CD,"FSK HOLDINGS LIMITED"),
("M0269","芝浦電子(Shibaura Electronics Co., Ltd)","acquirer_of",CD,"芝浦電子(Shibaura Electronics Co., Ltd)"),
("M0305","恆海建設股份有限公司","investee",CD,"本公司董事會決議參與恆海建設股份有限公司現金增資案"),
("M0323","Vizio, Inc","divested",CD,"代子公司Q-Run Holdings Ltd.公告處分Vizio, Inc股權"),
("M0323","Walmart Inc","share_buyer",CD,"Walmart Inc"),
("M0359","Aures Technologies S.A.","acquirer_of",CD,"本公司董事會決議收購Aures Technologies S.A.股權案"),
("M0377","富鑫人壽","investee",CD,"取得富鑫人壽股權"),
("M0395","Rivos Inc.","divested",CD,"Rivos Inc."),
("M0395","Meta Platforms, Inc.","share_buyer",CD,"Meta Platforms, Inc."),
("M0413","大聯大控股股份有限公司","acquired_by",PR,"公開收購人:大聯大控股股份有限公司"),
("M0431","國泰玉成置業開發股份有限公司","investee",CD,"代子公司三重置業地產股份有限公司公告取得國泰玉成置業開發股份有限公司"),
("M0467","東森海洋溫泉酒店股份有限公司","investee",CD,"公告本公司擬取得東森海洋溫泉酒店股份有限公司股權"),
("M0503","台北金融大樓股份有限公司","investee",CD,"公告本公司取得台北金融大樓股份有限公司普通股"),
("M0503","台灣伊藤忠投資股份有限公司","share_seller",CD,"交易相對人：台灣伊藤忠投資股份有限公司"),
("M0521","鑽石一號投資股份有限公司","investee",TM,"富邦金控代子公司富邦人壽公告取消參與鑽石一號投資股份有限公司現金增資"),
("M0539","元大期貨股份有限公司","investee",CD,"元大期貨股份有限公司"),
("M0557","I Aurora Co., Ltd.","investee",CD,"取得I Aurora Co., Ltd.之可贖回可轉換特別股"),
("M0575","鑫鑫永續能源股份有限公司","investee",CD,"新光人壽公告決議投資鑫鑫永續能源股份有限公司普通股"),
("M0593","漢民測試系統股份有限公司","investee",PR,"取得漢民測試系統股份有限公司首次公開發行之股票"),
("M0611","寵物好事股份有限公司","investee",CD,"代子公司三商家購投資股份有限公司公告董事會通過投資寵物好事股份有限公司"),
("M0611","健康便國際行銷有限公司","share_seller",CD,"健康便國際行銷有限公司"),
("M0629","Amber Investment Partners Limited","investee",CD,"Amber Investment Partners Limited(Cayman)"),
("M0629","Amber VC Investment Holdings Limited","share_seller",CD,"Amber VC Investment Holdings Limited"),
("M0629","Vistra Technology Limited","share_seller",CD,"Vistra Technology Limited"),
("M0647","富邦能源股份有限公司","investee",CD,"代子公司台灣大新創公告-董事決議參與富邦能源股份有限公司現金增資"),
("M0683","進滿投資股份有限公司","acquired_by",PR,"進滿投資股份有限公司、進富投資股份有限公司、璽富投資股份有限公司"),
("M0683","進富投資股份有限公司","acquired_by",PR,"進滿投資股份有限公司、進富投資股份有限公司、璽富投資股份有限公司"),
("M0683","璽富投資股份有限公司","acquired_by",PR,"進滿投資股份有限公司、進富投資股份有限公司、璽富投資股份有限公司"),
("M0701","力肯實業股份有限公司","acquirer_of",CD,"公開收購力肯實業股份有限公司之普通股股份"),
("M0719","FDK株式會社","acquirer_of",CD,"本公司董事會決議公開收購日本上市公司FDK株式會社普通股股份"),
("M0719","日本富士通株式會社","share_seller",CD,"日本富士通株式會社"),
("M0737","Primelco System Device (PSD)","acquirer_of",CD,"Primelco System Device (PSD)"),
("M0737","Primelco Visual Data (PVD)","acquirer_of",CD,"Primelco Visual Data (PVD)"),
("M0755","海峽會美食股份有限公司","investee",CD,"海峽會美食股份有限公司"),
("M0755","春作投資興業股份有限公司","share_seller",CD,"春作投資興業股份有限公司"),
("M0755","德年國際股份有限公司","share_seller",CD,"德年國際股份有限公司"),
("M0773","蘇州隆登電子科技有限公司","divested",CD,"公告本公司董事會通過處分重要子公司蘇州隆登電子科技有限公司100%股權案"),
("M0773","蘇州沃久企業管理有限公司","share_buyer",CD,"蘇州沃久企業管理有限公司"),
("M0773","蘇州沃可企業管理有限公司","share_buyer",CD,"蘇州沃可企業管理有限公司"),
("M0773","蘇州飛彪群瑪電子設備有限公司","share_buyer",CD,"蘇州飛彪群瑪電子設備有限公司"),
("M0791","PAS Appliance Systems, S.A. de C.V.","investee",CD,"取得PAS Appliance Systems, S.A. de C.V. 100%股權"),
("M0791","PAS Management Holding GmbH","share_seller",CD,"PAS Management Holding GmbH"),
("M0791","PAS Deutschland GmbH","share_seller",CD,"PAS Deutschland GmbH"),
("M0809","海利普電子科技(股)公司","investee",CD,"本公司董事會決議轉投資海利普電子科技(股)公司"),
("M0827","元隆電子股份有限公司","acquirer_of",CD,"元隆電子股份有限公司"),
("M0845","仲恩生醫科技股份有限公司","investee",CD,"交易相對人：仲恩生醫科技股份有限公司"),
("M0863","展望亞洲科技股份有限公司","divested",CD,"展望亞洲科技股份有限公司"),
("M0863","中化控股股份有限公司","share_buyer",CD,"中化控股股份有限公司"),
("M0881","如興製衣(薩爾瓦多)股份有限公司","divested",CD,"處分本公司持有之如興製衣(薩爾瓦多)股份有限公司股權"),
("M0899","濾能股份有限公司","investee",CD,"公告本公司取得濾能股份有限公司私募普通股"),
("M0917","Changsung Softgel System Ltd.","investee",CD,"Changsung Softgel System Ltd."),
("M0935","弘潔科技股份有限公司","investee",CD,"本公司擬以現金對價取得弘潔科技股份有限公司股權"),
("M0953","華碩電腦股份有限公司","litigation_counterparty",CD,"被告：華碩電腦股份有限公司"),
("M0989","龍佃海洋生物科技股份有限公司","acquirer_of",CD,"本公司公開收購龍佃海洋生物科技股份有限公司"),
("M1007","大研生醫國際股份有限公司","divested",CD,"大研生醫國際股份有限公司普通股"),
("M1025","福聯汽車事業股份有限公司(開曼)","divested",CD,"共同處分福聯汽車事業股份有限公司(開曼)股權"),
("M1025","新首航新興市場開發股份有限公司","share_buyer",CD,"新首航新興市場開發股份有限公司"),
("M1025","程揚投資股份有限公司(薩摩亞)","share_buyer",CD,"程揚投資股份有限公司(薩摩亞)"),
("M1043","Razberi Technologies, Inc.","litigation_counterparty",UK,"Razberi Technologies, Inc."),
("M1061","晁明電業股份有限公司","investee",CD,"代子公司中租迪和、合迪及仲信其共同子公司仲昱電業公告取得晁明電業股份有限公司現金增資股權"),
("M1079","台北金融大樓股份有限公司","investee",CD,"代子公司合作金庫商業銀行公告董事會決議通過投資台北金融大樓股份有限公司普通股"),
("M1079","台灣伊藤忠投資股份有限公司","share_seller",CD,"交易相對人：台灣伊藤忠投資股份有限公司"),
("M1097","東莞市國聯電子有限公司","acquirer_of",CD,"被收購公司：東莞市國聯電子有限公司"),
("M1097","深圳市國天電子股份有限公司","share_seller",CD,"深圳市國天電子股份有限公司"),
("M1115","樂點股份有限公司","divested",CD,"樂點股份有限公司普通股"),
("M1115","網銀國際股份有限公司","share_buyer",CD,"網銀國際股份有限公司"),
("M1169","TeleAlarm Europe GmbH","divested",CD,"進行處分TeleAlarm Europe GmbH"),
("M1169","PRIMEPULSE 3 Vorrats-GmbH","share_buyer",CD,"PRIMEPULSE 3 Vorrats-GmbH"),
("M1187","稜研科技股份有限公司","investee",CD,"稜研科技股份有限公司普通股"),
("M1205","Azurity Pharmaceuticals, Inc.","litigation_counterparty",UK,"Azurity Pharmaceuticals, Inc."),
("M1223","先進光電科技股份有限公司","litigation_counterparty",UK,"原告：先進光電科技股份有限公司"),
("M1241","中華電信股份有限公司嘉義營運處","litigation_counterparty",CD,"原告: 中華電信股份有限公司嘉義營運處"),
("M1259","TIDLOR HOLDINGS PUBLIC COMPANY LIMITED","investee",CD,"TIDLOR HOLDINGS PUBLIC COMPANY LIMITED"),
("M1259","9 BASIL PTE. LTD.","share_seller",CD,"9 BASIL PTE. LTD."),
("M1277","伯鑫工具股份有限公司","acquirer_of",CD,"公開收購伯鑫工具股份有限公司之普通股股份"),
("M1295","泉州三安半導體科技有限公司","litigation_counterparty",CD,"申請人：泉州三安半導體科技有限公司"),
("M1313","承傑有限公司","litigation_counterparty",CD,"上訴人：承傑有限公司"),
("M1331","三貝德數位文創股份有限公司","acquired_by",PR,"本公司對三貝德數位文創股份有限公司公開收購本公司普通股股份"),
("M1349","Medtronic,Inc.","contract_counterparty",TM,"契約相對人:Medtronic,Inc."),
("M1367","Tract Therapeutics, Inc.","merger_party",CD,"與Tract Therapeutics, Inc.之合併案"),
("M1385","精誠資訊股份有限公司","acquired_by",PR,"本公司對精誠資訊股份有限公司公開收購本公司普通股股份"),
("M1403","濾能股份有限公司","investee",CD,"濾能股份有限公司私募普通股"),
("M1439","大山電線電纜股份有限公司","litigation_counterparty",UK,"上訴人：大山電線電纜股份有限公司"),
("M1457","新特系統股份有限公司","investee",CD,"公告本公司董事會決議通過擬參與新特系統股份有限公司現金增資認購案"),
("M1475","Humax Networks, Inc.","investee",CD,"代子公司Superhero Patterns, Inc.公告董事會決議投資子公司Humax Networks, Inc."),
("M1511","eJoule International Limited","litigation_counterparty",PR,"eJoule International Limited."),
("M1529","高峰藥品材料(股)公司","investee",CD,"公告本公司董事會決議取得高峰藥品材料(股)公司普通股"),
("M1529","紳豐有限公司","share_seller",CD,"紳豐有限公司"),
("M1529","顧安工程顧問(股)公司","share_seller",CD,"顧安工程顧問(股)公司"),
("M1529","高端國際顧問有限公司","share_seller",CD,"高端國際顧問有限公司"),
("M1529","基能國際有限公司","share_seller",CD,"基能國際有限公司"),
("M1547","弋果文化事業股份有限公司","investee",CD,"本公司董事會決議通過取得弋果文化事業股份有限公司48.32%股權"),
("M1547","迪密特投資股份有限公司","share_seller",CD,"迪密特投資股份有限公司"),
("M1547","PERSEVERING INVESTMENT LTD","share_seller",CD,"PERSEVERING INVESTMENT LTD"),
("M1547","鉅曜投資有限公司","share_seller",CD,"鉅曜投資有限公司"),
("M1547","颶風投資有限公司","share_seller",CD,"颶風投資有限公司"),
("M1565","全球數位媒體股份有限公司","litigation_counterparty",CD,"本公司就與全球數位媒體股份有限公司106至109年11月頻道授權費用爭議之訴訟結果說明"),
("M1583","百和國際有限公司","investee",CD,"本公司增資百和國際有限公司應募百和興業股份有限公司現金增資案"),
("M1583","百和興業股份有限公司","investee",CD,"本公司增資百和國際有限公司應募百和興業股份有限公司現金增資案"),
]

recs = {}
with open(IN, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line:
            r = json.loads(line)
            recs[r["id"]] = r

errors = []
out = []
seen = set()
for rid, target, rel, st, quote in ROWS:
    if rid not in recs:
        errors.append(f"unknown id {rid}"); continue
    r = recs[rid]
    if rel not in RELS: errors.append(f"bad relation {rid} {rel}"); continue
    if st not in STATS: errors.append(f"bad status {rid} {st}"); continue
    if target not in quote: errors.append(f"target not in quote {rid} {target}"); continue
    if not (quote in r["title"] or quote in r["text"]): errors.append(f"quote not substring {rid} {quote}"); continue
    if len(quote) > 200: errors.append(f"quote too long {rid}"); continue
    key = (rid, target, rel)
    if key in seen: errors.append(f"dup {key}"); continue
    seen.add(key)
    out.append({"id": rid, "target": target, "relation": rel, "status": st, "quote": quote})

if errors:
    print("\n".join(errors)); sys.exit(1)

with open(OUT, "w", encoding="utf-8") as f:
    for o in out:
        f.write(json.dumps(o, ensure_ascii=False) + "\n")

ids_with_rows = {o["id"] for o in out}
zero = sorted(set(recs) - ids_with_rows)
print("input records:", len(recs))
print("rows written:", len(out))
print("records with zero rows:", len(zero), zero)
