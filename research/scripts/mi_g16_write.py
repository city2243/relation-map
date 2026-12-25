import json, os, sys

IN = "/tmp/claude-0/s/701532693709/scratchpad/mi_in/g16.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi_out/g16.jsonl"

C = "completed_or_decided"
P = "proposed"
T = "terminated"
U = "unknown"

# (id, target, relation, status, quote)
ROWS = [
    ("M0033", "台塑工業美國公司", "divested", C, "公告本公司處分台塑工業美國公司股權"),
    ("M0033", "台塑美國公司", "share_buyer", C, "交易相對人：台塑美國公司；與公司之關係：本公司原持有22.66%股權之轉投資公司"),
    ("M0051", "精奕興業股份有限公司", "litigation_counterparty", C, "原告：精奕興業股份有限公司 被告：王威程"),
    ("M0069", "力歐新能源股份有限公司", "litigation_counterparty", T, "公告本公司接獲臺灣新北地方法院寄送力歐新能源股份有限公司之民事撤回訴訟狀"),
    ("M0087", "鴻海精密工業股份有限公司", "acquired_by", C, "股份交換之標的公司名稱:鴻海精密工業股份有限公司"),
    ("M0105", "誠峰能源工業股份有限公司", "divested", C, "公告本公司董事會決議出售子公司誠峰能源工業股份有限公司"),
    ("M0123", "恒亞電工(昆山)有限公司", "divested", C, "本公司董事會通過處分恒亞電工(昆山)有限公司100%股權"),
    ("M0141", "LENZ Therapeutics, Inc.", "contract_counterparty", C, "和LENZ Therapeutics, Inc.(以下簡稱”LENZ”)簽署獨家授權合作協議"),
    ("M0159", "燁聯鋼鐵(股)公司", "investee", C, "公告本公司參與認購燁聯鋼鐵(股)公司私募普通股"),
    ("M0177", "Broadway Industrial Group Limited", "investee", C, "Broadway Industrial Group Limited （以下簡稱”BIGL”）普通股股票114,365,838股"),
    ("M0195", "普利恩股份有限公司", "merger_party", C, "普利恩股份有限公司(以下簡稱普利恩公司)"),
    ("M0231", "深圳恒驅電機有限公司", "divested", C, "代子公司富聯裕展科技(深圳)有限公司公告處分深圳恒驅電機有限公司股權"),
    ("M0231", "前海方舟資產管理有限公司", "share_buyer", C, "前海方舟資產管理有限公司"),
    ("M0249", "鑫蘊林科股份有限公司", "divested", C, "代子公司鴻棋國際投資股份有限公司公告處分鑫蘊林科股份有限公司股份"),
    ("M0249", "佳能企業股份有限公司", "share_buyer", C, "佳能企業股份有限公司"),
    ("M0249", "佳美投資股份有限公司", "share_buyer", C, "佳美投資股份有限公司"),
    ("M0249", "能率創新股份有限公司", "share_buyer", C, "能率創新股份有限公司"),
    ("M0249", "力天世紀投資股份有限公司", "share_buyer", C, "力天世紀投資股份有限公司"),
    ("M0249", "倢士恩投資股份有限公司", "share_buyer", C, "倢士恩投資股份有限公司"),
    ("M0249", "凱雋投資股份有限公司", "share_buyer", C, "凱雋投資股份有限公司"),
    ("M0249", "能率亞洲資本股份有限公司", "share_buyer", C, "能率亞洲資本股份有限公司"),
    ("M0249", "宏志實業股份有限公司", "share_buyer", C, "宏志實業股份有限公司"),
    ("M0249", "云辰投資股份有限公司", "share_buyer", C, "云辰投資股份有限公司"),
    ("M0249", "佳晉投資股份有限公司", "share_buyer", C, "佳晉投資股份有限公司"),
    ("M0249", "運賢企業股份有限公司", "share_buyer", C, "運賢企業股份有限公司"),
    ("M0249", "台灣大根國際貿易有限公司", "share_buyer", C, "台灣大根國際貿易有限公司"),
    ("M0249", "寶蘊林科智慧科技股份有限公司", "share_buyer", C, "寶蘊林科智慧科技股份有限公司"),
    ("M0249", "活水投資股份有限公司", "share_buyer", C, "活水投資股份有限公司"),
    ("M0267", "芝浦電子(Shibaura Electronics Co., Ltd)", "acquirer_of", P, "被收購公司: 芝浦電子(Shibaura Electronics Co., Ltd)"),
    ("M0285", "茂達電子股份有限公司", "acquirer_of", C, "公告本公司董事會決議通過公開收購茂達電子股份有限公司之普通股股份"),
    ("M0303", "Infineon Technologies LLC", "share_seller", C, "交易相對人：Infineon Technologies LLC與公司之關係：非關係人"),
    ("M0321", "昊儒電業股份有限公司", "divested", C, "昊儒電業股份有限公司之普通股"),
    ("M0321", "仲昱電業股份有限公司", "share_buyer", C, "仲昱電業股份有限公司，交易相對人非本公司關係人"),
    ("M0339", "聯暻半導體(山東)有限公司", "investee", C, "以取得聯暻半導體(山東)有限公司全部股權案"),
    ("M0339", "和艦芯片製造(蘇州)股份有限公司", "share_seller", C, "交易相對人：和艦芯片製造(蘇州)股份有限公司其與公司之關係：關係人"),
    ("M0357", "Nichia Corporation", "litigation_counterparty", U, "被告- Nichia Corporation and Nichia America Corporation"),
    ("M0357", "Nichia America Corporation", "litigation_counterparty", U, "被告- Nichia Corporation and Nichia America Corporation"),
    ("M0375", "願境網訊(股)公司", "divested", C, "董事會決議處分願境網訊(股)公司30%股份予KKCompany Technologies Inc."),
    ("M0375", "KKCompany Technologies Inc.", "share_buyer", C, "董事會決議處分願境網訊(股)公司30%股份予KKCompany Technologies Inc."),
    ("M0393", "Aeonsemi, Inc.", "investee", C, "Aeonsemi, Inc.；特別股"),
    ("M0411", "東捷科技股份有限公司", "investee", C, "公告本公司認購東捷科技股份有限公司私募普通股"),
    ("M0429", "南港國際一股份有限公司", "investee", C, "公告本公司取得南港國際一股份有限公司現金增資股權"),
    ("M0447", "No.1 Evergreen Shipping Agency (Thailand) Co., Ltd.", "divested", C, "No.1 Evergreen Shipping Agency (Thailand) Co., Ltd. 85%股權"),
    ("M0447", "Evergreen Agency (South Africa) (Pty) Ltd.", "divested", C, "No.2 Evergreen Agency (South Africa) (Pty) Ltd. 55%股權"),
    ("M0447", "PT Evergreen Shipping Agency Indonesia", "divested", C, "No.3 PT Evergreen Shipping Agency Indonesia 49%股權"),
    ("M0447", "長榮海運股份有限公司", "share_buyer", C, "長榮海運股份有限公司 (Peony Investment S.A.之關係人)"),
    ("M0465", "華膳空廚股份有限公司", "investee", C, "公告本公司取得華膳空廚股份有限公司股權事宜"),
    ("M0465", "Aldeburgh Ltd.", "share_seller", C, "交易相對人：Aldeburgh Ltd.及Deli Holdings Ltd."),
    ("M0465", "Deli Holdings Ltd.", "share_seller", C, "交易相對人：Aldeburgh Ltd.及Deli Holdings Ltd."),
    ("M0501", "京城證券股份有限公司", "divested", C, "公告本公司董事會決議出售子公司京城證券股份有限公司100%股權"),
    ("M0501", "街口網路金融科技股份有限公司", "share_buyer", C, "交易相對人：街口網路金融科技股份有限公司與本公司之關係：無"),
    ("M0519", "日盛證券投資信託股份有限公司", "merger_party", C, "與日盛證券投資信託股份有限公司（消滅公司，簡稱日盛投信）"),
    ("M0537", "國泰產業研發中心股份有限公司", "investee", C, "本公司代子公司國泰人壽公告增資國泰產業研發中心股份有限公司"),
    ("M0555", "順天醫藥生技(股)公司", "divested", C, "元大金控代子公司元大壹創投公告處分順天醫藥生技(股)公司私募普通股"),
    ("M0573", "台新金融控股股份有限公司", "merger_party", C, "台新金融控股股份有限公司(以下簡稱「台新金控」)"),
    ("M0627", "Amber Investment Partners Limited(Cayman)", "investee", C, "本公司董事會決議取得Amber Investment Partners Limited(Cayman) 100%股權"),
    ("M0627", "Amber VC Investment Holdings Limited", "share_seller", C, "Amber VC Investment Holdings Limited Vistra Technology Limited非關係人"),
    ("M0627", "Vistra Technology Limited", "share_seller", C, "Amber VC Investment Holdings Limited Vistra Technology Limited非關係人"),
    ("M0663", "Invenic Renewable Assets Corp.", "investee", C, "Invenic Renewable Assets Corp.，目前非關係人"),
    ("M0681", "日「⾦千」開發股份有限公司", "acquirer_of", C, "公告本公司董事會決議通過與日「⾦千」開發股份有限公司股份轉換案"),
    ("M0699", "Wētā FX Limited", "investee", C, "公告本公司董事會決議投資Wētā FX Limited普通股"),
    ("M0699", "WETA HOLDINGS LLC", "share_seller", C, "WETA HOLDINGS LLC;無"),
    ("M0717", "岱棱真空科技(無錫)有限公司", "divested", C, "代重要子公司岱稜科技(香港)有限公司公告擬簽訂出售岱棱真空科技(無錫)有限公司100%股權之股權轉讓協議"),
    ("M0717", "蘇州新倉佑汽車零部件有限公司", "share_buyer", C, "蘇州新倉佑汽車零部件有限公司，非關係人"),
    ("M0735", "智通聯網科技股份有限公司", "investee", C, "公告本公司董事會決議投資智通聯網科技股份有限公司普通股"),
    ("M0735", "台通光電股份有限公司", "share_seller", C, "台通光電股份有限公司；非為關係人自然人；非為關係人"),
    ("M0753", "蘇州柏宏納精工科技有限公司", "litigation_counterparty", T, "申請人：蘇州柏宏納精工科技有限公司 被申請人：精華國際投資有限公司"),
    ("M0753", "柏霆（蘇州）光電科技有限公司", "litigation_counterparty", T, "被申請人：精華國際投資有限公司、柏霆（蘇州）光電科技有限公司和 柏霆（江蘇）光電科技有限公司"),
    ("M0753", "柏霆（江蘇）光電科技有限公司", "litigation_counterparty", T, "被申請人：精華國際投資有限公司、柏霆（蘇州）光電科技有限公司和 柏霆（江蘇）光電科技有限公司"),
    ("M0771", "TAIWAN ANSYS TECHNOLOGIES CO.", "contract_counterparty", C, "TAIWAN ANSYS TECHNOLOGIES CO."),
    ("M0771", "Cadence Design Systems (Ireland) Limited", "contract_counterparty", C, "Cadence Design Systems (Ireland) Limited"),
    ("M0771", "Synopsys International Limited", "contract_counterparty", C, "Synopsys International Limited"),
    ("M0771", "iSTART-TEK INC.", "contract_counterparty", C, "iSTART-TEK INC."),
    ("M0771", "MAOJET TECHNOLOGY CORP.", "contract_counterparty", C, "MAOJET TECHNOLOGY CORP."),
    ("M0771", "NUROL, INC.", "contract_counterparty", C, "NUROL, INC."),
    ("M0771", "MOSTEC TECHNOLOGY CO., LTD.", "contract_counterparty", C, "MOSTEC TECHNOLOGY CO., LTD."),
    ("M0789", "Alpha Elektrotechnik AG", "investee", C, "董事會決議通過取得Alpha Elektrotechnik AG 100%股權"),
    ("M0789", "Pfiffner International AG", "share_seller", C, "交易相對人：Pfiffner International AG其與公司之關係：非為公司之關係人"),
    ("M0807", "濾能股份有限公司", "investee", P, "濾能股份有限公司以私募方式發行之普通股"),
    ("M0825", "塑美貝科技(股)公司", "investee", C, "代子公司日月光半導體製造(股)公司公告預計取得塑美貝科技(股)公司100%股權"),
    ("M0825", "日商住友化學(股)公司", "share_seller", C, "交易相對人: 日商住友化學(股)公司"),
    ("M0843", "人人化學製藥股份有限公司", "investee", C, "交易相對人：人人化學製藥股份有限公司與公司之關係：非屬關係人"),
    ("M0843", "人人化學製藥股份有限公司", "share_seller", C, "交易相對人：人人化學製藥股份有限公司與公司之關係：非屬關係人"),
    ("M0861", "昂沃生物科技股份有限公司", "investee", C, "交易相對人：昂沃生物科技股份有限公司與公司之關係：本公司間接持股4.00%"),
    ("M0879", "3Y Universal Company Limited", "investee", C, "公告本公司增加對子公司3Y Universal Company Limited間接持股至100%案"),
    ("M0879", "Century Eagle International Limited", "share_seller", C, "交易相對人：Century Eagle International Limited 4,900股"),
    ("M0915", "精湛光學科技股份有限公司", "acquired_by", U, "本公司對精湛光學科技股份有限公司公開收購本公司普通股股份"),
    ("M0933", "浙江視康優創醫療科技有限公司", "investee", C, "浙江視康優創醫療科技有限公司(名稱暫定) 取得股權67%"),
    ("M0933", "上海衛康光學眼鏡有限公司", "joint_venture_partner", C, "交易相對人：上海衛康光學眼鏡有限公司其與公司之關係：非關係人"),
    ("M0951", "華碩電腦股份有限公司", "litigation_counterparty", C, "被告：華碩電腦股份有限公司(ASUSTeK Computer, Inc.)"),
    ("M0969", "偉詮電子股份有限公司", "acquired_by", C, "成為偉詮電子股份有限公司百分之百子公司"),
    ("M0987", "和勤精機股份有限公司", "investee", C, "公告本公司認購和勤精機股份有限公司私募普通股"),
    ("M1005", "威邦投資股份有限公司", "acquired_by", U, "接獲威邦投資股份有限公司申報及公告之公開收購申報書"),
    ("M1023", "FORLAND AUTO TRADE HOLDING CO., LTD.", "divested", C, "共同處分FORLAND AUTO TRADE HOLDING CO., LTD.(福聯汽車事業股份有限公司(開曼))股權"),
    ("M1023", "新⾸航新興市場開發股份有限公司", "share_buyer", C, "新⾸航新興市場開發股份有限公司"),
    ("M1023", "程揚投資股份有限公司(薩摩亞)", "share_buyer", C, "程揚投資股份有限公司(薩摩亞)"),
    ("M1041", "Sulu Electric Power and Light Inc.", "divested", C, "代子公司AMLED International Systems Inc.公告處分Sulu Electric Power and Light Inc.股份"),
    ("M1041", "SAS Sunrise Inc.", "share_buyer", C, "交易相對人：SAS Sunrise Inc.與公司之關係：同為中美矽晶關係企業"),
    ("M1059", "仲昱電業股份有限公司", "investee", C, "代子公司仲信資融股份有限公司公告取得仲昱電業股份有限公司現金增資股權"),
    ("M1077", "臺灣證券交易所股份有限公司", "investee", C, "代子公司合作金庫商業銀行公告取得臺灣證券交易所股份有限公司普通股"),
    ("M1077", "道盈實業股份有限公司", "share_seller", C, "交易相對人：道盈實業股份有限公司(2)與公司之關係：非關係人"),
    ("M1113", "合亞通海船業股份有限公司", "investee", C, "合亞通海船業股份有限公司普通股"),
    ("M1131", "台灣精星科技(股)公司", "acquirer_of", C, "公告本公司董事會決議通過與台灣精星科技(股)公司股份轉換案"),
    ("M1149", "fJscaler Inc.", "investee", C, "公告本公司董事會決議參與fJscaler Inc.現金增資"),
    ("M1167", "稜研科技股份有限公司", "investee", C, "稜研科技股份有限公司普通股"),
    ("M1185", "嘉蒂保醫藥股份有限公司", "acquirer_of", P, "和嘉蒂保醫藥股份有限公司簽訂收購意向書"),
    ("M1203", "芯鼎科技股份有限公司", "divested", C, "本公司董事會決議處分芯鼎科技股份有限公司私募普通股"),
    ("M1203", "祥碩科技股份有限公司", "share_buyer", C, "祥碩科技股份有限公司；非為關係人"),
    ("M1221", "望隼科技股份有限公司", "litigation_counterparty", U, "本公司對望隼科技股份有限公司，向智慧財產及商業法院提起專利侵權訴訟"),
    ("M1239", "九暘電子股份有限公司", "investee", C, "公告董事會決議認購九暘電子股份有限公司私募普通股"),
    ("M1257", "和雲行動服務(股)公司", "divested", C, "公告本公司董事會決議處分重要子公司和雲行動服務(股)公司股權案"),
    ("M1257", "和運租車(股)公司", "share_buyer", C, "和運租車(股)公司，關係人"),
    ("M1311", "昆山意瑞特環保技術有限公司", "litigation_counterparty", T, "昆山意瑞特環保技術有限公司、江西聯茂電子科技有限公司"),
    ("M1311", "江西聯茂電子科技有限公司", "litigation_counterparty", T, "昆山意瑞特環保技術有限公司、江西聯茂電子科技有限公司"),
    ("M1329", "精誠金融科技股份有限公司", "divested", C, "精誠金融科技股份有限公司普通股"),
    ("M1347", "台塑生醫材料科技股份有限公司", "investee", C, "合資公司(暫命名為台塑生醫材料科技股份有限公司)"),
    ("M1347", "台塑生醫科技(股)公司", "joint_venture_partner", C, "台塑生醫科技(股)公司/非關係人"),
    ("M1365", "Miifix Digital Sdn Bhd", "investee", C, "代子公司Highpoint Service Network Sdn Bhd公告取得Miifix Digital Sdn Bhd普通股"),
    ("M1383", "E3 Displays, LLC", "acquirer_of", C, "代子公司公告收購E3 Displays, LLC公司"),
    ("M1383", "E3 Innovation, Inc.", "share_seller", C, "收購或受讓股份之交易對象):E3 Innovation, Inc."),
    ("M1401", "頤輝投資股份有限公司", "acquired_by", U, "本公司接獲頤輝投資股份有限公司及盛實投資股份有限公司申報及公告之公開收購申報書"),
    ("M1401", "盛實投資股份有限公司", "acquired_by", U, "本公司接獲頤輝投資股份有限公司及盛實投資股份有限公司申報及公告之公開收購申報書"),
    ("M1419", "皇后美學生物科技有限公司", "acquirer_of", C, "現金收購皇后美學生物科技有限公司及日瀅國際有限公司"),
    ("M1419", "日瀅國際有限公司", "acquirer_of", C, "現金收購皇后美學生物科技有限公司及日瀅國際有限公司"),
    ("M1437", "RTM INFO INC.", "investee", C, "(1)交易相對人：RTM INFO INC.(2)與公司之關係：本公司之子公司"),
    ("M1455", "智通聯網科技(股)公司", "divested", C, "董事會通過處分關聯企業智通聯網科技(股)公司之股權案"),
    ("M1455", "明泰科技(股)公司", "share_buyer", C, "明泰科技(股)公司；非本公司之關係人"),
    ("M1473", "SPI公司", "investee", C, "交易相對人：SPI公司與公司之關係：非本公司關係人"),
    ("M1491", "Sunrock Asset Management LLC", "investee", C, "代子公司Leadsun Renewable USA Inc.公告投資Sunrock Asset Management LLC特別股"),
    ("M1509", "勝陽能源(股)公司", "investee", C, "標的物之名稱：勝陽能源(股)公司"),
    ("M1509", "Global Renewable Power One Company Limited", "share_seller", C, "交易相對人：Global Renewable Power One Company Limited與公司之關係：非關係人"),
    ("M1527", "STARLITE CAPITAL PTE. LTD.", "acquired_by", C, "STARLITE CAPITAL PTE. LTD.(以下簡稱「STARLITE] )"),
    ("M1527", "nineM Pte Ltd", "acquired_by", C, "及其100%持股之子公司nineM Pte Ltd (以下簡稱「開曼群島SPV」)"),
    ("M1545", "亞洲教育平台股份有限公司", "acquirer_of", C, "本公司董事會決議通過公開收購亞洲教育平台股份有限公司普通股股份"),
    ("M1563", "創業家兄弟股份有限公司", "acquirer_of", P, "被收購有價證券之公開發行公司名稱:創業家兄弟股份有限公司"),
    ("M1581", "CIPEC Trading, Inc.", "investee", C, "代子公司CTCI Overseas Corp. Ltd.公告其董事會決議增資CIPEC Trading, Inc."),
    ("M1599", "香港聯守有限公司", "divested", C, "公告本公司擬處分持有之香港聯守有限公司"),
    ("M1599", "拓石投資有限公司", "share_buyer", C, "拓石投資有限公司（TUOSHI INVESTMENT LTD.）"),
]


def main():
    recs = {}
    with open(IN, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            recs[r["id"]] = r

    out, seen, dropped = [], set(), []
    for rid, target, rel, status, quote in ROWS:
        r = recs.get(rid)
        if r is None:
            dropped.append((rid, target, "no such id"))
            continue
        hay = (r.get("title") or "") + "\n" + (r.get("text") or "")
        if len(quote) > 200:
            dropped.append((rid, target, "quote too long"))
            continue
        if quote not in hay:
            dropped.append((rid, target, "quote not substring"))
            continue
        if target not in quote:
            dropped.append((rid, target, "target not in quote"))
            continue
        key = (rid, target, rel)
        if key in seen:
            dropped.append((rid, target, "duplicate"))
            continue
        seen.add(key)
        out.append({"id": rid, "target": target, "relation": rel, "status": status, "quote": quote})

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        for o in out:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")

    print("input records:", len(recs))
    print("rows written:", len(out))
    print("records with rows:", len({o["id"] for o in out}))
    print("records with zero rows:", sorted(set(recs) - {o["id"] for o in out}))
    print("dropped:", len(dropped))
    for d in dropped:
        print("  DROP", d)


if __name__ == "__main__":
    sys.exit(main())
