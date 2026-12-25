import json, sys
SCR = "/tmp/claude-0/s/701532693709/scratchpad"
IN = f"{SCR}/mi_in/g9.jsonl"
OUT = f"{SCR}/mi_out/g9.jsonl"
C = "completed_or_decided"; P = "proposed"; T = "terminated"; U = "unknown"

# (id, target, relation, status, quote)
rows = [
 ("M0008","嘉新國際股份有限公司","acquirer_of",C,"被收購公司：嘉新國際股份有限公司（以下簡稱「嘉新國際」）"),
 ("M0026","望德斯國際股份有限公司","investee",C,"取得望德斯國際股份有限公司30%股權案"),
 ("M0044","美好實業股份有限公司","divested",C,"美好實業股份有限公司(下稱「美好」)普通股股份"),
 ("M0044","尚鏵股份有限公司","share_buyer",C,"尚鏵股份有限公司；非關係人"),
 ("M0062","APG POLYTECH USA HOLDINGS, INC.","investee",C,"APG POLYTECH USA HOLDINGS, INC.普通股"),
 ("M0062","Corpus Christi Polymers, LLC","investee",C,"Corpus Christi Polymers, LLC股權"),
 ("M0080","奧地利商.蘭仁(股)公司","litigation_counterparty",C,"原告：奧地利商.蘭仁(股)公司被告：聚泰環保材料科技(股)公司"),
 ("M0098","台灣電力股份有限公司","litigation_counterparty",C,"法律事件之當事人:台灣電力股份有限公司"),
 ("M0116","Com.Steel Inox S.p.A.","investee",C,"義大利Com.Steel Inox S.p.A. 65%股權"),
 ("M0116","Com.Steel S.p.A.","share_seller",C,"交易相對人: Com.Steel S.p.A."),
 ("M0134","寰宇第一股份有限公司","contract_counterparty",T,"契約或承諾相對人:寰宇第一股份有限公司"),
 ("M0152","Mulga Iron Holdings Pty Ltd","investee",C,"取得Mulga Iron Holdings Pty Ltd股權"),
 ("M0170","昆山台緣新能源有限公司","investee",C,"併購昆山台緣新能源有限公司"),
 ("M0188","立景創新有限公司","divested",C,"立景創新有限公司普通股"),
 ("M0242","SAIGON STEC CO.,LTD.","investee",C,"SAIGON STEC CO.,LTD.股權"),
 ("M0242","Sharp Sensing Technology Corporation","share_seller",C,"1.Sharp Sensing Technology Corporation :關聯公司"),
 ("M0242","S-Takaya Electronics Industry Co., LTD","share_seller",C,"S-Takaya Electronics Industry Co., LTD"),
 ("M0260","智齡科技股份有限公司","acquirer_of",C,"智齡科技股份有限公司(以下簡稱智齡科技)"),
 ("M0278","芝浦電子(Shibaura Electronics Co., Ltd)","acquirer_of",C,"被收購公司: 芝浦電子(Shibaura Electronics Co., Ltd)"),
 ("M0296","精英電腦(蘇州工業園區)有限公司","divested",C,"處分其轉投資公司精英電腦(蘇州工業園區)有限公司股權"),
 ("M0296","江蘇吳中高科創業投資有限公司","share_buyer",C,"交易相對人：江蘇吳中高科創業投資有限公司"),
 ("M0314","昊儒電業股份有限公司","investee",C,"昊儒電業股份有限公司"),
 ("M0332","新中冠智能科技股份有限公司","investee",C,"新中冠智能科技股份有限公司股權"),
 ("M0332","福州合樽商贸有限公司","share_seller",C,"福州合樽商贸有限公司、非關係人"),
 ("M0332","福建众兴联合信息技术有限公司","share_seller",C,"福建众兴联合信息技术有限公司、非關係人"),
 ("M0368","星耀投資控股股份有限公司","investee",C,"星耀投資控股股份有限公司(以下簡稱「星耀控股」)"),
 ("M0368","星耀能源股份有限公司","divested",C,"星耀能源股份有限公司(以下簡稱「星耀能源」)普通股"),
 ("M0404","奕力科技股份有限公司","litigation_counterparty",C,"被告：奕力科技股份有限公司、碩望科技股份有限公司"),
 ("M0404","碩望科技股份有限公司","litigation_counterparty",C,"被告：奕力科技股份有限公司、碩望科技股份有限公司"),
 ("M0422","Rakon公司","divested",C,"處分本公司轉投資紐西蘭上市公司Rakon公司股票"),
 ("M0422","BOURNS, INC.","share_buyer",C,"交易相對人: BOURNS, INC.(公開收購方)"),
 ("M0440","川悅建設股份有限公司","investee",C,"擬參與川悅建設股份有限公司現金增資案"),
 ("M0458","嘉里國際物流股份有限公司","investee",C,"嘉里國際物流股份有限公司普通股股權"),
 ("M0458","台灣嘉里投資股份有限公司","share_seller",C,"台灣嘉里投資股份有限公司；本公司之關係人"),
 ("M0494","Germany BoBoQ GmbH","investee",C,"投資Germany BoBoQ GmbH股權"),
 ("M0512","第一金證券投資信託股份有限公司","merger_party",C,"第一金證券投資信託股份有限公司(存續公司，簡稱第一金投信)"),
 ("M0512","兆豐國際證券投資信託股份有限公司","merger_party",C,"兆豐國際證券投資信託股份有限公司(消滅公司，簡稱兆豐投信)"),
 ("M0512","合作金庫證券投資信託股份有限公司","merger_party",C,"合作金庫證券投資信託股份有限公司(消滅公司，簡稱合庫投信)"),
 ("M0530","Anthropic, PBC","investee",P,"擬參與Anthropic, PBC於美國掛牌之普通股初次公開發行"),
 ("M0548","保德信證券投資信託股份有限公司","investee",P,"本公司擬取得保德信證券投資信託股份有限公司之91.19954%股權"),
 ("M0548","The Prudential Insurance Company of America","share_seller",P,"交易相對人：The Prudential Insurance Company of America及Prudential International Investments Company, LLC"),
 ("M0548","Prudential International Investments Company, LLC","share_seller",P,"交易相對人：The Prudential Insurance Company of America及Prudential International Investments Company, LLC"),
 ("M0566","新光金融控股股份有限公司","merger_party",C,"台新金控公告董事會決議與新光金融控股股份有限公司合併"),
 ("M0584","台福宜號能源(股)公司","investee",C,"台福宜號能源(股)公司、非關係人"),
 ("M0602","中華電信越南有限公司","litigation_counterparty",C,"中華電信越南有限公司（下稱中華電信越南）"),
 ("M0602","中華電信股份有限公司","litigation_counterparty",C,"中華電信股份有限公司（下稱中華電信）"),
 ("M0638","聯能科技(深圳)有限公司","divested",C,"擬處分聯能科技(深圳)有限公司全部股權"),
 ("M0638","競華電子(深圳)有限公司","share_buyer",C,"交易相對人：競華電子(深圳)有限公司"),
 ("M0656","精誠資訊股份有限公司","acquirer_of",C,"被收購有價證券之公開發行公司名稱:精誠資訊股份有限公司"),
 ("M0674","IX Acquisition Corp.","investee",C,"參與IX Acquisition Corp.之私募普通股發行"),
 ("M0692","Tube Incorporated","divested",C,"董事會決議處分Tube Incorporated(簡稱Tube)全數股份"),
 ("M0710","磐儀科技股份有限公司","investee",C,"磐儀科技股份有限公司，私募普通股"),
 ("M0710","緯創資通股份有限公司","share_seller",C,"緯創資通股份有限公司,非關係人"),
 ("M0728","濱川企業股份有限公司","investee",C,'濱川企業股份有限公司 (下稱"濱川公司")'),
 ("M0746","長耀資產有限公司","acquired_by",P,"公開收購人:長耀資產有限公司及華允資產管理股份有限公司"),
 ("M0746","華允資產管理股份有限公司","acquired_by",P,"公開收購人:長耀資產有限公司及華允資產管理股份有限公司"),
 ("M0764","鏵友益科技股份有限公司","investee",C,"公告本公司董事會決議認購鏵友益科技股份有限公司私募普通股"),
 ("M0782","瀚泰能源股份有限公司","investee",C,"擬認購關係人瀚泰能源股份有限公司甲種可轉換累積特別股"),
 ("M0800","美國安堤格里斯公司(Entegris, Inc.)","litigation_counterparty",U,"原告:美國安堤格里斯公司(Entegris, Inc.)"),
 ("M0818","Advanced China Enterprises Limited","acquirer_of",C,"(1)Advanced China Enterprises Limited 普通股20,000,000股"),
 ("M0818","Rich More Investments Limited","acquirer_of",C,"(2)Rich More Investments Limited 普通股20,000,000股"),
 ("M0836","盛創能源股份有限公司","investee",C,"董事會通過收購盛創能源股份有限公司80%股權案"),
 ("M0836","盛齊綠能股份有限公司","share_seller",C,"聯嘉光電股份有限公司及盛齊綠能股份有限公司"),
 ("M0854","世紀民生科技股份有限公司","acquired_by",P,"本公司對世紀民生科技股份有限公司及星雲電腦股份有限公司公開收購本公司普通股股份之相關事宜說明"),
 ("M0854","星雲電腦股份有限公司","acquired_by",P,"本公司對世紀民生科技股份有限公司及星雲電腦股份有限公司公開收購本公司普通股股份之相關事宜說明"),
 ("M0872","睿邑生物科技股份有限公司","divested",C,"處分子公司睿邑生物科技股份有限公司股權"),
 ("M0908","學禾國際文化事業股份有限公司","litigation_counterparty",U,"上訴人:學禾國際文化事業股份有限公司（下稱學禾公司）"),
 ("M0926","健亞生物科技(股)公司","divested",C,"以健亞生物科技(股)公司普通股股票轉換易威生醫科技(股)公司新發行之普通股"),
 ("M0926","易威生醫科技(股)公司","investee",C,"交易相對人：易威生醫科技(股)公司與公司之關係：非關係人"),
 ("M0944","欣德芮股份有限公司","investee",C,"公告董事會決議取得欣德芮股份有限公司股權"),
 ("M0944","堡森有限公司","share_seller",C,"法人共3人堡森有限公司詠葳有限公司索亞有限公司"),
 ("M0944","詠葳有限公司","share_seller",C,"法人共3人堡森有限公司詠葳有限公司索亞有限公司"),
 ("M0944","索亞有限公司","share_seller",C,"法人共3人堡森有限公司詠葳有限公司索亞有限公司"),
 ("M0962","CarUX Holding Limited","investee",C,"代子公司Asuspower Corporation公告董事會決議通過投資CarUX Holding Limited"),
 ("M0980","誠拓興業股份有限公司","acquired_by",P,"本公司對誠拓興業股份有限公司公開收購本公司普通股股份之相關事宜說明"),
 ("M0998","多方科技股份有限公司","divested",C,"本公司處分多方科技股份有限公司股權案"),
 ("M0998","多方科技股份有限公司","share_buyer",C,"多方科技股份有限公司與公司之關係：非本公司之關係人"),
 ("M1016","萬年清環境工程股份有限公司","acquirer_of",C,"擬公開收購標的公司萬年清環境工程股份有限公司"),
 ("M1034","博聯生技股份有限公司","investee",C,"公告本公司董事會決議通過擬以現金為對價取得博聯生技股份有限公司100%股權"),
 ("M1034","宇博控股股份有限公司","share_seller",C,"宇博控股股份有限公司；與本公司關係：董事長為同一人"),
 ("M1052","宏易創新國際股份有限公司","investee",C,"宏易創新國際股份有限公司私募普通股有價證券"),
 ("M1070","Vegesentials Limited","litigation_counterparty",C,"(1)原告：Vegesentials Limited及Fibre Water Limited"),
 ("M1070","Fibre Water Limited","litigation_counterparty",C,"(1)原告：Vegesentials Limited及Fibre Water Limited"),
 ("M1088","造隆電氣工程股份有限公司","investee",C,"代子公司兆曜電機工程股份有限公司公告收購造隆電氣工程股份有限公司及勤曜電氣工程股份有限公司100%股份"),
 ("M1088","勤曜電氣工程股份有限公司","investee",C,"代子公司兆曜電機工程股份有限公司公告收購造隆電氣工程股份有限公司及勤曜電氣工程股份有限公司100%股份"),
 ("M1106","財團法人證券投資人及期貨交易人保護中心","litigation_counterparty",C,"(1)財團法人證券投資人及期貨交易人保護中心(以下簡稱投保中心)"),
 ("M1124","全球數位媒體股份有限公司","litigation_counterparty",U,"與全球數位媒體股份有限公司(以下簡稱全球數位)就"),
 ("M1142","天蔥國際股份有限公司","investee",C,"天蔥國際股份有限公司私募普通股"),
 ("M1160","匯旭電力股份有限公司","divested",C,"子公司匯旭電力股份有限公司100%股權"),
 ("M1196","禾達材料科技股份有限公司","merger_party",C,"消滅公司:禾達材料科技股份有限公司(以下簡稱禾達材料公司)"),
 ("M1214","泰福生技股份有限公司","merger_party",C,"擬與泰福生技股份有限公司(以下簡稱泰福生技"),
 ("M1232","台塑新智能科技股份有限公司","investee",C,"台塑新智能科技股份有限公司；本公司持有25%股權之轉投資公司"),
 ("M1250","Jabbly Pharmaceuticals, LLC","contract_counterparty",C,"Jabbly Pharmaceuticals, LLC"),
 ("M1268","敦品創新伍號杏林股份有限公司","investee",C,"敦品創新伍號杏林股份有限公司普通股"),
 ("M1304","昆山意瑞特環保技術有限公司","litigation_counterparty",U,"被告：昆山意瑞特環保技術有限公司、江西聯茂電子科技有限公司"),
 ("M1304","江西聯茂電子科技有限公司","litigation_counterparty",U,"被告：昆山意瑞特環保技術有限公司、江西聯茂電子科技有限公司"),
 ("M1322","睛航生物醫學股份有限公司","divested",C,"睛航生物醫學股份有限公司-帳入"),
 ("M1322","視航生物醫學股份有限公司","share_buyer",C,"交易相對人：視航生物醫學股份有限公司"),
 ("M1322","視航生物醫學股份有限公司","investee",C,"交易相對人：視航生物醫學股份有限公司"),
 ("M1340","探網科技股份有限公司","investee",C,"探網科技股份有限公司普通股"),
 ("M1358","ZEN Energy Pty Ltd","investee",C,"ZEN Energy Pty Ltd 普通股"),
 ("M1376","復盛應用科技股份有限公司","acquired_by",P,"公開收購人:復盛應用科技股份有限公司"),
 ("M1412","Together Computer Inc.","investee",C,"Together Computer Inc.特別股"),
 ("M1430","Avenue Therapeutics, Inc.","litigation_counterparty",U,"聲請人：Avenue Therapeutics, Inc.（下稱「Avenue」）"),
 ("M1448","佳能國際股份有限公司","divested",C,"佳能國際股份有限公司普通股"),
 ("M1448","佳能企業股份有限公司","share_buyer",C,"交易相對人：佳能企業股份有限公司"),
 ("M1466","信立化學股份有限公司","acquired_by",P,"公開收購人:信立化學股份有限公司和世紀民生科技股份有限公司"),
 ("M1466","世紀民生科技股份有限公司","acquired_by",P,"公開收購人:信立化學股份有限公司和世紀民生科技股份有限公司"),
 ("M1484","reMarkable Holding AS","investee",C,"公告本公司董事會通過擬投資reMarkable Holding AS 特別股案"),
 ("M1502","誠拓興業股份有限公司","investee",C,"投資誠拓興業股份有限公司"),
 ("M1520","上海吾貝貿易有限公司","litigation_counterparty",C,"原告：上海吾貝貿易有限公司被告；天津羅昇企業有限公司"),
 ("M1538","宏易創新國際股份有限公司","investee",C,"宏易創新國際股份有限公司私募普通股"),
 ("M1556","國光電力(股)公司","investee",C,"交易相對人：國光電力(股)公司"),
]

recs = {}
for l in open(IN, encoding="utf-8"):
    r = json.loads(l); recs[r["id"]] = r
ok, bad, seen = [], [], set()
for rid, tgt, rel, st, q in rows:
    r = recs.get(rid)
    reason = None
    if r is None: reason = "no record"
    elif tgt not in q: reason = "target not in quote"
    elif len(q) > 200: reason = "quote too long"
    elif q not in (r["title"] + r["text"]): reason = "quote not substring"
    elif (rid, tgt, rel) in seen: reason = "duplicate"
    if reason: bad.append((rid, tgt, rel, reason))
    else:
        seen.add((rid, tgt, rel))
        ok.append({"id": rid, "target": tgt, "relation": rel, "status": st, "quote": q})
with open(OUT, "w", encoding="utf-8") as f:
    for o in ok: f.write(json.dumps(o, ensure_ascii=False) + "\n")
print("written", len(ok), "dropped", len(bad))
for b in bad: print("DROP", b)
print("records with rows:", len({o['id'] for o in ok}), "of", len(recs))
