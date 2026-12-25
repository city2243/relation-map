import json, sys

IN = "/tmp/claude-0/s/701532693709/scratchpad/mi_in/g17.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi_out/g17.jsonl"

# (id, target, relation, status, quote) -- judgement rows written by hand
R = [
("M0016","景勛投資實業有限公司","litigation_counterparty","completed_or_decided","原告：景勛投資實業有限公司被告：泰山企業股份有限公司"),
("M0034","台塑美國公司","investee","completed_or_decided","交易相對人：台塑美國公司；與公司之關係：本公司原持有22.66%股權之轉投資公司"),
("M0052","虹京資源股份有限公司","investee","completed_or_decided","虹京資源股份有限公司股權"),
("M0052","虹京環保股份有限公司","share_seller","completed_or_decided","虹京環保股份有限公司，無"),
("M0070","嘉鑲開發建築股份有限公司","investee","completed_or_decided","交易相對人：嘉鑲開發建築股份有限公司其與公司之關係：本公司持有50%股權"),
("M0088","鴻海精密工業股份有限公司","merger_party","completed_or_decided","股份交換之標的公司名稱:鴻海精密工業股份有限公司"),
("M0106","Mitsui Grinding Wheel Co.,Ltd.","investee","completed_or_decided","Mitsui Grinding Wheel Co.,Ltd. ; 普通股"),
("M0106","Mitsui Mining & Smelting Co., Ltd.","share_seller","completed_or_decided","Mitsui Mining & Smelting Co., Ltd. 非關係人"),
("M0124","盛日儲能科技股份有限公司","investee","completed_or_decided","盛日儲能科技股份有限公司，非關係人"),
("M0142","LENZ Therapeutics, Inc.","contract_counterparty","completed_or_decided","交易對象：LENZ Therapeutics, Inc.；與公司之關係：非屬關係人"),
("M0160","聯守有限公司","divested","completed_or_decided","聯守有限公司股權亞麥有限公司股權聯欣鋼鐵有限公司股權聯宏礦業有限公司股權"),
("M0160","亞麥有限公司","divested","completed_or_decided","聯守有限公司股權亞麥有限公司股權聯欣鋼鐵有限公司股權聯宏礦業有限公司股權"),
("M0160","聯欣鋼鐵有限公司","divested","completed_or_decided","聯守有限公司股權亞麥有限公司股權聯欣鋼鐵有限公司股權聯宏礦業有限公司股權"),
("M0160","聯宏礦業有限公司","divested","completed_or_decided","聯守有限公司股權亞麥有限公司股權聯欣鋼鐵有限公司股權聯宏礦業有限公司股權"),
("M0160","拓石投資有限公司","share_buyer","completed_or_decided","交易相對人：拓石投資有限公司（TUOSHI INVESTMENT LTD.）與公司之關係：非關係人"),
("M0196","聯詠科技股份有限公司","divested","completed_or_decided","公告本公司處分聯詠科技股份有限公司證券之相關資料"),
("M0214","開鴻能源股份有限公司","investee","completed_or_decided","開鴻能源股份有限公司;普通股"),
("M0232","Sharp Fukuyama Laser CO., LTD.","investee","completed_or_decided","Sharp Fukuyama Laser CO., LTD.;普通股"),
("M0232","Sharp Corporation","share_seller","completed_or_decided","Sharp Corporation；關聯公司"),
("M0250","Churchill Capital Corp XI","investee","completed_or_decided","Churchill Capital Corp XI普通股"),
("M0268","芝浦電子(Shibaura Electronics Co., Ltd)","acquirer_of","completed_or_decided","被收購公司: 芝浦電子(Shibaura Electronics Co., Ltd)"),
("M0286","芝浦電子(Shibaura Electronics Co., Ltd)","acquirer_of","completed_or_decided","被收購公司: 芝浦電子(Shibaura Electronics Co., Ltd)"),
("M0304","LumiLens Inc.","investee","completed_or_decided","LumiLens Inc. ; 非關係人"),
("M0322","Krico Company Limited","investee","completed_or_decided","透過新設子公司以約新台幣3億元取得Krico Company Limited 100%股權"),
("M0322","Krico Fortune Co., Ltd(BVI)","share_seller","completed_or_decided","Krico Fortune Co., Ltd(BVI)、Daido Corporation(Japan)及其他自然人"),
("M0322","Daido Corporation","share_seller","completed_or_decided","Krico Fortune Co., Ltd(BVI)、Daido Corporation(Japan)及其他自然人"),
("M0178","Broadway Industrial Group Limited","investee","completed_or_decided","Broadway Industrial Group Limited （以下簡稱”BIGL”）普通股股票39,874,438股"),
("M1222","旭邦有限公司","investee","completed_or_decided","公告本公司董事會決議通過收購旭邦有限公司100%股權案"),
("M0340","廈門凌陽華芯科技股份有限公司","investee","completed_or_decided","廈門凌陽華芯科技股份有限公司4,755萬股股份"),
("M0340","Giant Rock Inc.","share_seller","completed_or_decided","交易相對人：Giant Rock Inc.、Rich Asia Inc.、Talent Gold Corp.、廈門聯和集成電路產業股權投資基金合夥企業（有限合夥）、惠霖科技股份有限公司"),
("M0340","Rich Asia Inc.","share_seller","completed_or_decided","交易相對人：Giant Rock Inc.、Rich Asia Inc.、Talent Gold Corp.、廈門聯和集成電路產業股權投資基金合夥企業（有限合夥）、惠霖科技股份有限公司"),
("M0340","Talent Gold Corp.","share_seller","completed_or_decided","交易相對人：Giant Rock Inc.、Rich Asia Inc.、Talent Gold Corp.、廈門聯和集成電路產業股權投資基金合夥企業（有限合夥）、惠霖科技股份有限公司"),
("M0340","惠霖科技股份有限公司","share_seller","completed_or_decided","交易相對人：Giant Rock Inc.、Rich Asia Inc.、Talent Gold Corp.、廈門聯和集成電路產業股權投資基金合夥企業（有限合夥）、惠霖科技股份有限公司"),
("M0358","宇瞻科技股份有限公司","investee","completed_or_decided","宇瞻科技股份有限公司；非本公司關係人"),
("M0376","KKCompany Technologies Inc.","investee","completed_or_decided","交易相對人：KKCompany Technologies Inc.(2)與公司之關係：無"),
("M0394","奕力科技股份有限公司","contract_counterparty","completed_or_decided","奕力科技股份有限公司；非關係人"),
("M0412","暉盛科技股份有限公司","investee","completed_or_decided","公告本公司認購暉盛科技股份有限公司私募普通股"),
("M0430","南港國際二股份有限公司","investee","completed_or_decided","交易相對人：南港國際二股份有限公司與公司關係：關係人"),
("M0448","Evergreen Shipping Agency (India) Pvt. Ltd.","investee","completed_or_decided","Evergreen Shipping Agency (India) Pvt. Ltd. 100%股權"),
("M0448","Peony Investment S.A.","share_seller","completed_or_decided","1. 交易對象：Peony Investment S.A. (本公司之關係人)"),
("M0466","東森海洋溫泉酒店股份有限公司","investee","completed_or_decided","交易相對人：東森海洋溫泉酒店股份有限公司與公司之關係：本公司直接持股60.41%"),
("M0484","Rolls-Royce PLC","contract_counterparty","completed_or_decided","交易相對人：Rolls-Royce PLC與公司之關係：無"),
("M0502","甲盛開發事業有限公司","litigation_counterparty","unknown","相對人：甲盛開發事業有限公司"),
("M0520","深圳騰富博投資有限公司","divested","completed_or_decided","深圳騰富博投資有限公司；股權"),
("M0520","北京驛碼神通信息技術有限公司","share_buyer","completed_or_decided","北京驛碼神通信息技術有限公司；非關係人"),
("M0538","寶山水務股份有限公司","investee","completed_or_decided","(1)寶山水務股份有限公司(2)與公司關係:無"),
("M0556","Anbang Group Holdings Co. Ltd.","litigation_counterparty","completed_or_decided","聲請人：Anbang Group Holdings Co. Ltd.（安邦控股）"),
("M0556","Anbang Life InsuranceCo. Ltd.","litigation_counterparty","completed_or_decided","Anbang Life InsuranceCo. Ltd.（現更名為大家人壽）"),
("M0574","台新金融控股股份有限公司","merger_party","completed_or_decided","本公司與台新金融控股股份有限公司(以下簡稱「台新金控」)於113年8月22日分別經各自董事會同意進行合併"),
("M0592","漢民測試系統股份有限公司","investee","completed_or_decided","交易相對人:漢民測試系統股份有限公司與公司之關係:無"),
("M0628","Amber Investment Partners Limited(Cayman)","investee","completed_or_decided","Amber Investment Partners Limited(Cayman)；普通股"),
("M0628","Amber VC Investment Holdings Limited","share_seller","completed_or_decided","Amber VC Investment Holdings Limited Vistra Technology Limited非關係人"),
("M0628","Vistra Technology Limited","share_seller","completed_or_decided","Amber VC Investment Holdings Limited Vistra Technology Limited非關係人"),
("M0646","台灣諾基亞通信股份有限公司","contract_counterparty","completed_or_decided","台灣諾基亞通信股份有限公司；無"),
("M0682","煥松投資股份有限公司","contract_counterparty","terminated","契約相對人:煥松投資股份有限公司、生之寶國際再生醫學科技股份有限公司"),
("M0682","生之寶國際再生醫學科技股份有限公司","contract_counterparty","terminated","契約相對人:煥松投資股份有限公司、生之寶國際再生醫學科技股份有限公司"),
("M0700","力肯實業股份有限公司","acquirer_of","completed_or_decided","力肯實業股份有限公司(以下簡稱「力肯實業」或「被收購公司」)"),
("M0718","大瑞科技股份有限公司","investee","completed_or_decided","標的公司：大瑞科技股份有限公司"),
("M0718","上海飛凱材料科技股份有限公司","share_seller","completed_or_decided","交易相對人(如合併另一方公司、分割讓與他公司、收購或受讓股份之交易對象):上海飛凱材料科技股份有限公司"),
("M0736","富蘭登科技股份有限公司","investee","completed_or_decided","被收購公司：富蘭登科技股份有限公司"),
("M0754","海峽會美食股份有限公司","investee","completed_or_decided","標的物之名稱：海峽會美食股份有限公司"),
("M0754","春作投資興業股份有限公司","share_seller","completed_or_decided","非關係人:春作投資興業股份有限公司及德年國際股份有限公司"),
("M0754","德年國際股份有限公司","share_seller","completed_or_decided","非關係人:春作投資興業股份有限公司及德年國際股份有限公司"),
("M0772","蘇州隆登電子科技有限公司","divested","completed_or_decided","公告本公司董事會通過處分重要子公司蘇州隆登電子科技有限公司100%股權案"),
("M0772","蘇州蘭生沃德企業管理有限公司","share_buyer","completed_or_decided","蘇州蘭生沃德企業管理有限公司指定之對象"),
("M0790","新富生光電(深圳)有限公司","investee","completed_or_decided","取得新富生光電(深圳)有限公司100%股權"),
("M0790","興國發展有限公司","share_seller","completed_or_decided","交易相對人：興國發展有限公司其與公司之關係：非為公司之關係人"),
("M0808","聯策科技股份有限公司","investee","completed_or_decided","擬以每股私募價格135元，認購聯策科技股份有限公司2,000,000股普通股"),
("M0826","元隆電子股份有限公司","acquirer_of","completed_or_decided","公開收購元隆電子股份有限公司（以下簡稱“元隆電子”）"),
("M0844","艾柏生技股份有限公司","investee","completed_or_decided","艾柏生技股份有限公司（下稱「艾柏」）原股東持有之普通股股票"),
("M0862","展望亞洲科技股份有限公司","divested","proposed","展望亞洲科技股份有限公司2.事實發生日"),
("M0880","如興(尼加拉瓜)股份有限公司","divested","completed_or_decided","如興(尼加拉瓜)股份有限公司股權"),
("M0898","濾能股份有限公司","investee","completed_or_decided","交易相對人：濾能股份有限公司與本公司關係：非關係人"),
("M0916","Guangzhou Sanitary & Entertainment Products Co., Ltd.","litigation_counterparty","unknown","原告:Guangzhou Sanitary & Entertainment Products Co., Ltd.（以 GROWNSY Direct 名義營業，以下簡稱GROWNSY）"),
("M0934","晶碩光學股份有限公司","litigation_counterparty","terminated","原告：晶碩光學股份有限公司被告：望隼科技股份有限公司"),
("M0952","華碩電腦股份有限公司","litigation_counterparty","completed_or_decided","被告：華碩電腦股份有限公司(ASUSTeK Computer, Inc.)"),
("M0988","台鋼能源股份有限公司","divested","proposed","子公司台鋼能源股份有限公司普通股"),
("M1006","威邦投資股份有限公司","acquired_by","proposed","本公司對威邦投資股份有限公司公開收購本公司普通股股份之相關事宜說明"),
("M1024","福聯汽車事業股份有限公司(開曼)","divested","completed_or_decided","本公司公告與子公司共同處分福聯汽車事業股份有限公司(開曼)股權"),
("M1024","新首航新興市場開發股份有限公司","share_buyer","completed_or_decided","新首航新興市場開發股份有限公司/關係人程揚投資股份有限公司(薩摩亞)"),
("M1024","程揚投資股份有限公司(薩摩亞)","share_buyer","completed_or_decided","新首航新興市場開發股份有限公司/關係人程揚投資股份有限公司(薩摩亞)"),
("M1042","Sulu Electric Power and Light Inc.","investee","completed_or_decided","Sulu Electric Power and Light Inc.股份"),
("M1042","AMLED International Systems Inc.","share_seller","completed_or_decided","交易相對人：AMLED International Systems Inc.(Philippines)與公司之關係：同為中美矽晶關係企業"),
("M1060","昊升三號電業股份有限公司","investee","completed_or_decided","昊升三號電業股份有限公司之股權"),
("M1096","華廈建築(股)公司","divested","completed_or_decided","公告本公司董事會決議處分子公司華廈建築(股)公司100%股權案"),
("M1096","唯新投資股份有限公司","share_buyer","completed_or_decided","交易相對人：唯新投資股份有限公司、明凱投資股份有限公司、順晟投資股份有限公司其與公司之關係：關係人"),
("M1096","明凱投資股份有限公司","share_buyer","completed_or_decided","交易相對人：唯新投資股份有限公司、明凱投資股份有限公司、順晟投資股份有限公司其與公司之關係：關係人"),
("M1096","順晟投資股份有限公司","share_buyer","completed_or_decided","交易相對人：唯新投資股份有限公司、明凱投資股份有限公司、順晟投資股份有限公司其與公司之關係：關係人"),
("M1114","PACIFIC SHIPBUILDING JSC","contract_counterparty","completed_or_decided","PACIFIC SHIPBUILDING JSC"),
("M1150","連雲港明鼎置業有限公司","divested","completed_or_decided","以本公司持有之連雲港明鼎置業有限公司60%股權，全數轉讓予連雲港盛宇置業有限公司"),
("M1150","連雲港盛宇置業有限公司","share_buyer","completed_or_decided","以本公司持有之連雲港明鼎置業有限公司60%股權，全數轉讓予連雲港盛宇置業有限公司"),
("M1168","KATEK SE","acquirer_of","completed_or_decided","Kontron AG董事會通過將透過其子公司Kontron Acquisition GmbH進行收購KATEK SE"),
("M1168","PRIMEPULSE SE","share_seller","completed_or_decided","交易相對人(如合併另一方公司、分割讓與他公司、收購或受讓股份之交易對象):PRIMEPULSE SE"),
("M1186","濾能股份有限公司","investee","completed_or_decided","交易相對人：濾能股份有限公司與本公司關係：非關係人"),
("M1204","創星電路設計股份有限公司","acquirer_of","completed_or_decided","標的公司：創星電路設計股份有限公司"),
("M1240","HamminX Ltd.","investee","completed_or_decided","(1)交易相對人：HamminX Ltd.(2)無"),
("M1258","HFC (Cambodia) Microfinance Plc","investee","completed_or_decided","本公司董事會決議取得柬埔寨HFC (Cambodia) Microfinance Plc部分股權案"),
("M1294","湖北三安光電有限公司","litigation_counterparty","completed_or_decided","申請人：湖北三安光電有限公司被申請人：惠特科技股份有限公司"),
("M1312","承傑有限公司","litigation_counterparty","completed_or_decided","上訴人：承傑有限公司(下稱承傑公司)被上訴人：本公司"),
("M1330","三貝德數位文創股份有限公司","acquired_by","proposed","公開收購人:三貝德數位文創股份有限公司"),
("M1348","濾能股份有限公司","investee","completed_or_decided","交易相對人：濾能股份有限公司。與公司之關係：無。"),
("M1366","信力生技股份有限公司","contract_counterparty","completed_or_decided","交易相對人:信力生技股份有限公司及碩德生技股份有限公司與公司之關係:非屬關係人"),
("M1366","碩德生技股份有限公司","contract_counterparty","completed_or_decided","交易相對人:信力生技股份有限公司及碩德生技股份有限公司與公司之關係:非屬關係人"),
("M1384","精誠資訊股份有限公司","acquired_by","proposed","公開收購人:精誠資訊股份有限公司"),
("M1402","盛實投資股份有限公司","acquired_by","proposed","本公司對盛實投資股份有限公司及頤輝投資股份有限公司公開收購本公司普通股股份之相關事宜說明"),
("M1402","頤輝投資股份有限公司","acquired_by","proposed","本公司對盛實投資股份有限公司及頤輝投資股份有限公司公開收購本公司普通股股份之相關事宜說明"),
("M1438","大山電線電纜股份有限公司","litigation_counterparty","completed_or_decided","原告:大山電線電纜股份有限公司(下稱大山公司)被告:本公司"),
("M1474","Superhero Patterns, Inc.","investee","completed_or_decided","交易相對人：Superhero Patterns, Inc.與公司之關係：本公司關係人"),
("M1492","維特克能源有限公司","investee","completed_or_decided","代孫公司麗升六福股份有限公司公告投資維特克能源有限公司"),
("M1492","Restar Corporation","share_seller","completed_or_decided","（Restar Corporation）與公司之關係：無"),
("M1528","STARLITE CAPITAL PTE. LTD.","merger_party","completed_or_decided","STARLITE CAPITAL PTE. LTD.(以下簡稱「STARLITE] )"),
("M1528","nineM Pte Ltd","merger_party","completed_or_decided","及其100%持股之子公司nineM Pte Ltd"),
("M1546","亞洲教育平台股份有限公司","acquirer_of","proposed","被收購有價證券之公開發行公司名稱:亞洲教育平台股份有限公司(以下簡稱「被收購公司」)"),
("M1564","創業家兄弟股份有限公司","acquirer_of","completed_or_decided","被收購有價證券之公開發行公司名稱:創業家兄弟股份有限公司"),
("M1582","百和國際有限公司","investee","completed_or_decided","百和國際有限公司(英屬維京群島，以下簡稱“百和國際公司”)股份"),
("M1600","信立化學工業股份有限公司","acquired_by","proposed","公開收購人:信立化學工業股份有限公司"),
]

ZERO_EXPECTED = {"M0610","M0664","M0970","M1078","M1132","M1276","M1420","M1456","M1510"}
# M0178 and M1222 now have rows; the zero-row set above is the intended skip list.

recs = {}
order = []
with open(IN, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        o = json.loads(line)
        recs[o["id"]] = o
        order.append(o["id"])

seen = set()
good, dropped = [], []
for (rid, target, rel, status, quote) in R:
    rec = recs.get(rid)
    reason = None
    if rec is None:
        reason = "no such id"
    elif len(quote) > 200:
        reason = "quote too long"
    elif target not in quote:
        reason = "target not in quote"
    elif not (quote in rec["title"] or quote in rec["text"]):
        reason = "quote not substring of title/text"
    elif (rid, target, rel) in seen:
        reason = "duplicate"
    if reason:
        dropped.append((rid, target, rel, reason))
        continue
    seen.add((rid, target, rel))
    good.append({"id": rid, "target": target, "relation": rel, "status": status, "quote": quote})

with open(OUT, "w", encoding="utf-8") as f:
    for g in good:
        f.write(json.dumps(g, ensure_ascii=False) + "\n")

with_rows = {g["id"] for g in good}
zero = [i for i in order if i not in with_rows]
print("input records:", len(order))
print("rows written:", len(good))
print("records with rows:", len(with_rows))
print("zero-row records:", zero)
print("zero-row matches expectation:", set(zero) == ZERO_EXPECTED)
print("dropped:", dropped)
