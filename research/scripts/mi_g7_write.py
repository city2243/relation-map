import json, os, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN = os.path.join(BASE, "mi_in", "g7.jsonl")
OUT = os.path.join(BASE, "mi_out", "g7.jsonl")

RELATIONS = {"investee", "divested", "share_seller", "share_buyer", "acquirer_of",
             "acquired_by", "merger_party", "joint_venture_partner",
             "contract_counterparty", "litigation_counterparty"}
STATUSES = {"completed_or_decided", "proposed", "terminated", "unknown"}

CD = "completed_or_decided"
PR = "proposed"
TM = "terminated"

# (id, target, relation, status, quote)
ROWS = [
    ("M0006", "鼎豐參號投資股份有限公司", "investee", CD, "公告本公司參與投資鼎豐參號投資股份有限公司"),
    ("M0042", "台塑新智能科技股份有限公司", "investee", CD, "公告本公司增加投資台塑新智能科技股份有限公司"),
    ("M0060", "APG POLYTECH USA HOLDINGS, INC.", "investee", CD, "代子公司FEIH公告董事會決議投資APG POLYTECH USA HOLDINGS, INC.再轉投資Corpus Christi Polymers, LLC"),
    ("M0060", "Corpus Christi Polymers, LLC", "joint_venture_partner", CD, "代子公司FEIH公告董事會決議投資APG POLYTECH USA HOLDINGS, INC.再轉投資Corpus Christi Polymers, LLC"),
    ("M0078", "福發實業股份有限公司", "investee", CD, "本公司取得福發實業股份有限公司股票"),
    ("M0078", "蒂宅空間設計有限公司", "share_seller", CD, "關係人之法人股東：蒂宅空間設計有限公司"),
    ("M0078", "平盛投資(股)公司", "share_seller", CD, "非關係人之法人股東如下：平盛投資(股)公司、特凱利有限公司、寬霖國際(股)公司、康禾投資(股)公司、宇恩國際有限公司、芯宇有限公司，共計6家"),
    ("M0078", "特凱利有限公司", "share_seller", CD, "非關係人之法人股東如下：平盛投資(股)公司、特凱利有限公司、寬霖國際(股)公司、康禾投資(股)公司、宇恩國際有限公司、芯宇有限公司，共計6家"),
    ("M0078", "寬霖國際(股)公司", "share_seller", CD, "非關係人之法人股東如下：平盛投資(股)公司、特凱利有限公司、寬霖國際(股)公司、康禾投資(股)公司、宇恩國際有限公司、芯宇有限公司，共計6家"),
    ("M0078", "康禾投資(股)公司", "share_seller", CD, "非關係人之法人股東如下：平盛投資(股)公司、特凱利有限公司、寬霖國際(股)公司、康禾投資(股)公司、宇恩國際有限公司、芯宇有限公司，共計6家"),
    ("M0078", "宇恩國際有限公司", "share_seller", CD, "非關係人之法人股東如下：平盛投資(股)公司、特凱利有限公司、寬霖國際(股)公司、康禾投資(股)公司、宇恩國際有限公司、芯宇有限公司，共計6家"),
    ("M0078", "芯宇有限公司", "share_seller", CD, "非關係人之法人股東如下：平盛投資(股)公司、特凱利有限公司、寬霖國際(股)公司、康禾投資(股)公司、宇恩國際有限公司、芯宇有限公司，共計6家"),
    ("M0096", "株式會社小糸製作所", "contract_counterparty", TM, "3.契約或承諾相對人:株式會社小糸製作所"),
    ("M0114", "鴻翊國際股份有限公司", "investee", CD, "公告決議認購鴻翊國際股份有限公司私募普通股"),
    ("M0132", "台塑中華先進化學股份有限公司", "investee", CD, "公告本公司參與投資成立台塑中華先進化學股份有限公司"),
    ("M0150", "湖北榮成再生科技有限公司", "investee", CD, "代重要子公司榮成環科公告董事會決議增資湖北榮成再生科技有限公司"),
    ("M0168", "豪展醫療科技股份有限公司", "acquirer_of", PR, "公告本公司公開收購豪展醫療科技股份有限公司普通股"),
    ("M0204", "Delta Controls Germany GmbH", "investee", CD, "本公司代子公司Delta International Holding Limited B.V.公告取得Delta Controls Germany GmbH股權"),
    ("M0222", "Vizio, Inc", "divested", CD, "代子公司Foxconn Assembly Holding Corporation公告處分Vizio, Inc股份"),
    ("M0222", "Walmart Inc", "share_buyer", CD, "Walmart Inc :無"),
    ("M0240", "Competition Team Ireland Limited", "divested", CD, "公告處分 Competition Team Ireland Limited 股份"),
    ("M0240", "Foxconn Holdings B.V.", "share_buyer", CD, "Foxconn Holdings B.V.；關聯公司"),
    ("M0258", "FSK L&S Co., Ltd.", "divested", CD, "代子公司JUSDA INTERNATIONAL LIMITED公告處分FSK L&S Co., Ltd.股份"),
    ("M0258", "SK NETWORKS CO., LTD.", "share_buyer", CD, "SK NETWORKS CO., LTD.;無"),
    ("M0276", "芝浦電子(Shibaura Electronics Co., Ltd)", "acquirer_of", PR, "被收購公司: 芝浦電子(Shibaura Electronics Co., Ltd)"),
    ("M0294", "Element Labs Ltd.", "investee", CD, "代子公司Emerging Fund, L.P.公告投資Element Labs Ltd."),
    ("M0312", "兆基管理顧問股份有限公司", "investee", CD, "本公司董事會通過投資兆基管理顧問股份有限公司"),
    ("M0330", "ZT Group Int’l,Inc", "divested", PR, "超微半導體收購ZT Group Int’l,Inc"),
    ("M0330", "超微半導體(AMD)", "share_buyer", PR, "超微半導體(AMD)，非關係人"),
    ("M0348", "Advanced Micro Devices, Inc.", "litigation_counterparty", CD, "聲請人為Advanced Micro Devices, Inc.及ATI Technologies ULC"),
    ("M0348", "ATI Technologies ULC", "litigation_counterparty", CD, "聲請人為Advanced Micro Devices, Inc.及ATI Technologies ULC"),
    ("M0366", "補丁科技股份有限公司", "investee", CD, "公告本公司投資補丁科技股份有限公司普通股"),
    ("M0384", "喵皇科技股份有限公司", "share_buyer", PR, "喵皇科技股份有限公司5.:不適用"),
    ("M0402", "敦泰電子股份有限公司", "litigation_counterparty", CD, "被告:敦泰電子股份有限公司"),
    ("M0438", "鼎固置業股份有限公司", "investee", CD, "公告本公司擬參與鼎固置業股份有限公司現金增資"),
    ("M0456", "裕普風能控股(股)公司", "investee", CD, "代子公司裕民風能航運(股)公司公告增資裕普風能控股(股)公司"),
    ("M0492", "Freshtea Japan株式會社", "investee", CD, "代子公司展欣企業控股有限公司公告董事會決議取得Freshtea Japan株式會社 60%股權"),
    ("M0492", "京王電鐵株式會社", "share_seller", CD, "交易相對人：京王電鐵株式會社"),
    ("M0510", "玉山金融控股股份有限公司", "acquired_by", CD, "本公司擬與玉山金融控股股份有限公司(下稱玉山金)進行股份轉換"),
    ("M0528", "Space Exploration Technologies Corp.", "investee", CD, "Space Exploration Technologies Corp. 之普通股"),
    ("M0564", "第一金證券投資信託股份有限公司", "merger_party", CD, "第一金證券投資信託股份有限公司（存續公司，簡稱第一金投信）"),
    ("M0582", "星耀能源股份有限公司", "divested", CD, "星耀能源股份有限公司（以下簡稱星耀能源）（處分）"),
    ("M0582", "星耀控股股份有限公司", "investee", CD, "星耀控股股份有限公司（以下簡稱星耀控股）（暫名）（取得）"),
    ("M0600", "兆豐國際證券投資信託股份有限公司", "merger_party", CD, "兆豐國際證券投資信託股份有限公司(消滅公司，簡稱兆豐投信)"),
    ("M0600", "合作金庫證券投資信託股份有限公司", "merger_party", CD, "合作金庫證券投資信託股份有限公司(消滅公司，簡稱合庫投信)"),
    ("M0600", "華南永昌證券投資信託股份有限公司", "merger_party", CD, "華南永昌證券投資信託股份有限公司(消滅公司，簡稱華南永昌投信)"),
    ("M0636", "茂宣", "joint_venture_partner", CD, "文曄及茂宣合資新設WT Morrihan"),
    ("M0636", "WT Morrihan Investment Limited", "investee", CD, "新設立之子公司WT Morrihan Investment Limited"),
    ("M0654", "精誠資訊股份有限公司", "acquirer_of", PR, "被收購公司：精誠資訊股份有限公司(股票代號：6214"),
    ("M0672", "SD Global Vietnam Limited Liability Company", "investee", CD, "SD Global Vietnam Limited Liability Company 股權"),
    ("M0672", "Ryukil CNS Co., Ltd.", "share_seller", CD, "Ryukil CNS Co., Ltd.；非關係人"),
    ("M0690", "經緯航太科技(股)公司", "investee", CD, "代子公司鼎創有限公司公告取得經緯航太科技(股)公司私募普通股"),
    ("M0708", "琉園股份有限公司", "acquirer_of", PR, "公開收購琉園股份有限公司普通股股份"),
    ("M0726", "濱川企業股份有限公司", "investee", CD, '濱川企業股份有限公司 (下稱"濱川公司")'),
    ("M0744", "VIZIO Holding Corp.", "divested", CD, "VIZIO Holding Corp.普通股股票"),
    ("M0744", "Walmart Inc.", "share_buyer", CD, "交易相對人：Walmart Inc.其與公司之關係：無"),
    ("M0762", "原廣科技股份有限公司", "divested", CD, "處分子公司原廣科技股份有限公司股權"),
    ("M0762", "治冠科技工業股份有限公司", "share_buyer", CD, "治冠科技工業股份有限公司7.:不適用。"),
    ("M0780", "為升電裝工業股份有限公司", "litigation_counterparty", CD, "原告:為升電裝工業股份有限公司"),
    ("M0798", "喜可士股份有限公司", "investee", CD, "標的物之名稱:喜可士股份有限公司"),
    ("M0816", "三暢開發股份有限公司", "investee", CD, "三暢開發股份有限公司(以下稱三暢開發)普通股"),
    ("M0834", "葳天科技股份有限公司", "acquirer_of", PR, "公告公開收購葳天科技股份有限公司普通股"),
    ("M0852", "鼎祐健康事業股份有限公司", "acquired_by", PR, "對鼎祐健康事業股份有限公司與臺北作想股份有限公司公開收購本公司普通股股份"),
    ("M0852", "臺北作想股份有限公司", "acquired_by", PR, "對鼎祐健康事業股份有限公司與臺北作想股份有限公司公開收購本公司普通股股份"),
    ("M0870", "廣東東陽光藥業(股)", "contract_counterparty", TM, "與廣東東陽光藥業(股)合意終止N11005(口服胰島素)在中國授權協議"),
    ("M0888", "恆伸股份有限公司", "litigation_counterparty", CD, "被 告：恆伸股份有限公司"),
    ("M0906", "煙台顯華科技集團股份有限公司", "litigation_counterparty", CD, "被告：煙台顯華科技集團股份有限公司、大立顯華光電材料股份有限公司"),
    ("M0906", "大立顯華光電材料股份有限公司", "litigation_counterparty", CD, "被告：煙台顯華科技集團股份有限公司、大立顯華光電材料股份有限公司"),
    ("M0924", "易威生醫科技(股)公司", "merger_party", CD, "本公司以股份轉換方式處分所持健亞生物科技(股)公司全部股份，並取得易威生醫科技(股)公司新發行普通股"),
    ("M0924", "健亞生物科技(股)公司", "divested", CD, "本公司以股份轉換方式處分所持健亞生物科技(股)公司全部股份，並取得易威生醫科技(股)公司新發行普通股"),
    ("M0942", "思納捷科技股份有限公司", "investee", CD, "本公司代重要子公司新世紀資通股份有限公司公告董事會決議取得思納捷科技股份有限公司股權"),
    ("M0960", "Apex Circuit(Thailand) Co., Ltd.", "investee", CD, "補充公告:本公司董事會決議增資重要子公司Apex Circuit(Thailand) Co., Ltd."),
    ("M0978", "歐普仕化學科技股份有限公司", "investee", CD, "歐普仕化學科技股份有限公司普通股"),
    ("M0978", "新應材股份有限公司", "share_seller", CD, "交易相對人：新應材股份有限公司"),
    ("M0996", "LABORATOIRE ICAUNAIS POURENCAISSEMENT ET MONETIQUE (LIEM)", "investee", CD, "公告本公司取得LABORATOIRE ICAUNAIS POURENCAISSEMENT ET MONETIQUE (LIEM)之股權"),
    ("M0996", "SLAM", "share_seller", CD, "SLAM；無Ahmed MERROUK"),
    ("M1014", "詠昇電子股份有限公司", "acquirer_of", PR, "被收購有價證券之公開發行公司名稱:詠昇電子股份有限公司"),
    ("M1014", "上曜建設開發股份有限公司", "joint_venture_partner", PR, "公開收購人之公司名稱: 上曜建設開發股份有限公司"),
    ("M1050", "鑽全實業股份有限公司", "investee", CD, "董事會決議認購鑽全實業股份有限公司私募普通股"),
    ("M1068", "義暘綠電股份有限公司", "investee", CD, "義暘綠電股份有限公司之股權"),
    ("M1068", "力暘能源股份有限公司", "share_seller", CD, "力暘能源股份有限公司；關係人"),
    ("M1086", "揚智科技股份有限公司", "investee", CD, "參與揚智科技股份有限公司私募現金增資發行普通股案"),
    ("M1104", "駿富國際開發股份有限公司", "investee", CD, "標的公司：駿富國際開發股份有限公司"),
    ("M1104", "夏姿人文建設股份有限公司", "share_seller", CD, "夏姿人文建設股份有限公司哲霖開發股份有限公司鈞臨投資股份有限公司"),
    ("M1104", "哲霖開發股份有限公司", "share_seller", CD, "夏姿人文建設股份有限公司哲霖開發股份有限公司鈞臨投資股份有限公司"),
    ("M1104", "鈞臨投資股份有限公司", "share_seller", CD, "夏姿人文建設股份有限公司哲霖開發股份有限公司鈞臨投資股份有限公司"),
    ("M1122", "全球數位媒體股份有限公司", "litigation_counterparty", CD, "債權人 全球數位媒體股份有限公司"),
    ("M1140", "台信電訊股份有限公司", "acquired_by", PR, "本公司對台信電訊股份有限公司公開收購本公司普通股股份"),
    ("M1158", "Global Testing Corporation Limited", "acquirer_of", PR, "本公司擬以協議安排（Scheme of Arrangement）方式收購Global Testing Corporation Limited"),
    ("M1194", "AOP Orphan Pharmaceuticals GmbH", "litigation_counterparty", CD, "相對人：AOP Orphan Pharmaceuticals GmbH（簡稱AOP）"),
    ("M1212", "泰福生技股份有限公司", "merger_party", PR, "本公司擬與泰福生技股份有限公司"),
    ("M1230", "先進光電科技股份有限公司", "litigation_counterparty", TM, "原告：先進光電科技股份有限公司"),
    ("M1266", "鈞翰智能股份有限公司", "investee", CD, "鈞翰智能股份有限公司普通股"),
    ("M1284", "神雋股份有限公司", "merger_party", PR, "神雋股份有限公司 (以下簡稱：神雋公司)"),
    ("M1284", "奇邑科技股份有限公司", "merger_party", PR, "奇邑科技股份有限公司 (以下簡稱: 奇邑公司)"),
    ("M1302", "臺北大眾捷運股份有限公司", "contract_counterparty", TM, "3.契約或承諾相對人:臺北大眾捷運股份有限公司"),
    ("M1320", "資廚管理顧問股份有限公司", "investee", CD, "被收購公司：資廚管理顧問股份有限公司"),
    ("M1320", "iCHEF CO., LTD.", "share_seller", CD, "交易對象):iCHEF CO., LTD."),
    ("M1374", "StemCyte International Ltd.", "investee", CD, "交易相對人：StemCyte International Ltd.與公司之關係：本公司之關聯企業"),
    ("M1410", "Allied World Surplus Lines Insurance Company", "litigation_counterparty", CD, "Allied World Surplus Lines Insurance Company（Allied World案）"),
    ("M1410", "Medical Guardian, LLC", "litigation_counterparty", CD, "被告：Medical Guardian, LLC、Affiliated Monitoring LLC及本公司"),
    ("M1410", "Affiliated Monitoring LLC", "litigation_counterparty", CD, "被告：Medical Guardian, LLC、Affiliated Monitoring LLC及本公司"),
    ("M1428", "Avenue Therapeutics, Inc.", "litigation_counterparty", CD, "被授權人：Avenue Therapeutics, Inc.（下稱「Avenue」）"),
    ("M1428", "Avenue Therapeutics, Inc.", "contract_counterparty", CD, "被授權人：Avenue Therapeutics, Inc.（下稱「Avenue」）"),
    ("M1446", "益石能源股份有限公司", "divested", CD, "益石能源股份有限公司普通股"),
    ("M1446", "澤豐管理顧問股份有限公司", "share_buyer", CD, "交易相對人：澤豐管理顧問股份有限公司、友立實業股份有限公司、瑛瑞投資有限公司、劉育昌、易晶綠能系統有限公司"),
    ("M1446", "友立實業股份有限公司", "share_buyer", CD, "交易相對人：澤豐管理顧問股份有限公司、友立實業股份有限公司、瑛瑞投資有限公司、劉育昌、易晶綠能系統有限公司"),
    ("M1446", "瑛瑞投資有限公司", "share_buyer", CD, "交易相對人：澤豐管理顧問股份有限公司、友立實業股份有限公司、瑛瑞投資有限公司、劉育昌、易晶綠能系統有限公司"),
    ("M1446", "易晶綠能系統有限公司", "share_buyer", CD, "交易相對人：澤豐管理顧問股份有限公司、友立實業股份有限公司、瑛瑞投資有限公司、劉育昌、易晶綠能系統有限公司"),
    ("M1482", "藍新科技股份有限公司", "divested", CD, "藍新科技股份有限公司普通股"),
    ("M1500", "來穎科技股份有限公司", "divested", PR, "來穎科技股份有限公司(以下簡稱：來穎)普通股股權"),
    ("M1518", "江陰市澳星電氣有限公司", "litigation_counterparty", CD, "與江陰市澳星電氣有限公司合同相關之案件"),
    ("M1536", "全球數位媒體股份有限公司", "litigation_counterparty", CD, "本公司與全球數位媒體股份有限公司(以下簡稱全球數位)"),
    ("M1554", "久裕國際投資股份有限公司", "acquired_by", PR, "本公司對久裕國際投資股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1590", "潤泰創新開發股份有限公司", "investee", CD, "公告本公司擬購買潤泰創新開發股份有限公司股權事宜"),
    ("M1590", "三菱地所株式會社", "share_seller", CD, "交易相對人：三菱地所株式會社"),
]

def main():
    recs = {}
    order = []
    with open(IN, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            recs[r["id"]] = r
            order.append(r["id"])

    out, errors, seen = [], [], set()
    for rid, target, rel, st, quote in ROWS:
        r = recs.get(rid)
        if r is None:
            errors.append(f"{rid}: unknown id"); continue
        if rel not in RELATIONS: errors.append(f"{rid}: bad relation {rel}"); continue
        if st not in STATUSES: errors.append(f"{rid}: bad status {st}"); continue
        if len(quote) > 200: errors.append(f"{rid}: quote too long"); continue
        if target not in quote: errors.append(f"{rid}: target not in quote: {target}"); continue
        if not (quote in r["title"] or quote in r["text"]):
            errors.append(f"{rid}: quote not substring of title/text: {quote[:40]}..."); continue
        key = (rid, target, rel)
        if key in seen: errors.append(f"{rid}: duplicate {key}"); continue
        seen.add(key)
        out.append({"id": rid, "target": target, "relation": rel, "status": st, "quote": quote})

    if errors:
        print("VALIDATION ERRORS:")
        for e in errors: print("  " + e)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    good_ids = {o["id"] for o in out}
    with open(OUT, "w", encoding="utf-8") as f:
        for o in out:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    zero = [i for i in order if i not in good_ids]
    print(f"input records: {len(order)}")
    print(f"rows written: {len(out)}")
    print(f"records with zero rows: {len(zero)}: {' '.join(zero)}")
    print(f"row validation errors: {len(errors)}")

if __name__ == "__main__":
    sys.exit(main())
