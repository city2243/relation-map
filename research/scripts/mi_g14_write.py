import json, sys

IN = "/tmp/claude-0/s/701532693709/scratchpad/mi_in/g14.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi_out/g14.jsonl"

RELATIONS = {"investee", "divested", "share_seller", "share_buyer", "acquirer_of",
             "acquired_by", "merger_party", "joint_venture_partner",
             "contract_counterparty", "litigation_counterparty"}
STATUSES = {"completed_or_decided", "proposed", "terminated", "unknown"}

CD = "completed_or_decided"
PR = "proposed"

# (id, target, relation, status, quote)
ROWS = [
    ("M0013", "萬達寵物事業(股)公司", "investee", CD,
     "代子公司凱友投資(股)公司公告認購萬達寵物事業(股)公司私募普通股"),
    ("M0031", "台灣德亞瑪股份有限公司", "divested", PR,
     "公告本公司處分台灣德亞瑪股份有限公司股權"),
    ("M0031", "台塑德山精密化學股份有限公司", "merger_party", PR,
     "交易相對人：台塑德山精密化學股份有限公司"),
    ("M0049", "詠昇電子公司", "acquirer_of", CD,
     "公告董事會決議公開收購詠昇電子公司普通股股份"),
    ("M0085", "NCL Energy Sdn Bhd", "investee", CD,
     "NCL Energy Sdn Bhd 普通股"),
    ("M0103", "正富集團國際有限公司", "divested", PR,
     "公告本公司董事會決議出售子公司正富集團國際有限公司(JFG INTERNATIONAL CORPORATION)股權案"),
    ("M0121", "華邦電子股份有限公司", "investee", CD,
     "本公司董事會決議參與華邦電子股份有限公司現金增資認股案"),
    ("M0139", "漢達生技醫藥股份有限公司", "investee", CD,
     "本公司董事會決議認購漢達生技醫藥股份有限公司私募普通股"),
    ("M0157", "燁聯鋼鐵(股)公司", "investee", CD,
     "公告本公司參與認購燁聯鋼鐵(股)公司私募普通股"),
    ("M0175", "智易科技股份有限公司", "litigation_counterparty", CD,
     "公告本公司與智易科技股份有限公司、薪豐商業有限公司侵權訴訟案判決之聲明上訴"),
    ("M0175", "薪豐商業有限公司", "litigation_counterparty", CD,
     "公告本公司與智易科技股份有限公司、薪豐商業有限公司侵權訴訟案判決之聲明上訴"),
    ("M0193", "銀川欣安瑞電氣有限公司", "investee", CD,
     "銀川欣安瑞電氣有限公司 普通股"),
    ("M0247", "ZF Foxconn Chassis Modules GmbH", "investee", CD,
     "代子公司 Foxconn EV Netherlands Axle System B.V.公告取得ZF Foxconn Chassis Modules GmbH特別股"),
    ("M0265", "Nippon Yttrium Co., Ltd.", "divested", CD,
     "代子公司TOKIN Corporation公告處分Nippon Yttrium Co., Ltd.之股權"),
    ("M0265", "Mitsui Mining & Smelting Co., Ltd.", "share_buyer", CD,
     "Mitsui Mining & Smelting Co., Ltd.，非關係人"),
    ("M0283", "芝浦電子(Shibaura Electronics Co., Ltd)", "acquirer_of", PR,
     "被收購公司: 芝浦電子(Shibaura Electronics Co., Ltd)"),
    ("M0301", "華新麗華股份有限公司", "investee", CD,
     "本公司董事會決議參與認購華新麗華股份有限公司現金增資案"),
    ("M0319", "睿禾控股(股)公司", "investee", CD,
     "本公司董事會通過參與睿禾控股(股)公司現金增資累計達新台幣3億元"),
    ("M0337", "聯暻半導體(山東)有限公司", "investee", CD,
     "矽統半導體(山東)有限公司取得聯暻半導體(山東)有限公司全部股權"),
    ("M0337", "和艦芯片製造(蘇州)股份有限公司", "share_seller", CD,
     "交易相對人：和艦芯片製造(蘇州)股份有限公司其與公司之關係：關係人"),
    ("M0355", "Seoul Semiconductor Co., Ltd", "litigation_counterparty", "unknown",
     "本公司對Seoul Semiconductor Co., Ltd提出專利侵權訴訟"),
    ("M0373", "富采控股股份有限公司", "investee", CD,
     "取得富采控股股份有限公司私募普通股畸零股"),
    ("M0391", "神準科技股份有限公司", "investee", CD,
     "本公司董事會決議通過擬參與神準科技股份有限公司現金增資認購案"),
    ("M0409", "科達利實業公司", "joint_venture_partner", CD,
     "公告本公司與科達利實業公司(深交所:002850)及盟英科技公司合資成立新公司"),
    ("M0409", "盟英科技公司", "joint_venture_partner", CD,
     "公告本公司與科達利實業公司(深交所:002850)及盟英科技公司合資成立新公司"),
    ("M0445", "潤泰營造股份有限公司", "investee", CD,
     "公告本公司購買潤泰營造股份有限公司100%股權"),
    ("M0445", "匯弘投資股份有限公司", "share_seller", CD,
     "匯弘投資股份有限公司，為本公司之關係人"),
    ("M0445", "盈家投資股份有限公司", "share_seller", CD,
     "盈家投資股份有限公司，為本公司之關係人"),
    ("M0445", "任盈實業股份有限公司", "share_seller", CD,
     "任盈實業股份有限公司，為本公司之關係人"),
    ("M0445", "潤華染織廠股份有限公司", "share_seller", CD,
     "潤華染織廠股份有限公司，為本公司之關係人"),
    ("M0481", "連江縣馬祖連江航業有限公司", "litigation_counterparty", CD,
     "連江縣政府、連江縣馬祖連江航業有限公司及高鼎遊艇股份有限公司"),
    ("M0481", "新華航業公司", "litigation_counterparty", CD,
     "連江縣政府、連江航業有限公司、高鼎遊艇股份有限公司及新華航業公司對二審結果提出上訴"),
    ("M0499", "World Gym International, LLC.", "investee", CD,
     "本公司取得World Gym International, LLC.100%股權"),
    ("M0499", "World Gym International, LLC.", "contract_counterparty", CD,
     "World Gym International, LLC. / 本公司之商標授權公司"),
    ("M0517", "鑽石高新投資股份有限公司", "investee", CD,
     "富邦金控代子公司富邦人壽公告參與鑽石高新投資股份有限公司現金增資"),
    ("M0535", "南港國際一股份有限公司", "investee", CD,
     "代子公司國泰人壽公告增資南港國際一股份有限公司"),
    ("M0553", "Pentagon City", "litigation_counterparty", CD,
     "元大金控代子公司元大儲蓄銀行(韓國)公告Pentagon City民事訴訟案第三審判決結果"),
    ("M0571", "鑽石高新投資股份有限公司", "investee", "terminated",
     "台新金控代子公司台新人壽公告終止執行鑽石高新投資股份有限公司現金增資投資案"),
    ("M0607", "京饌餐旅事業股份有限公司", "investee", CD,
     "公告本公司董事會決議取得京饌餐旅事業股份有限公司67%股權。"),
    ("M0625", "群創能源科技股份有限公司", "litigation_counterparty", "unknown",
     "原告：群創能源科技股份有限公司被告：盛齊綠能股份有限公司"),
    ("M0643", "至偉科技股份有限公司", "investee", CD,
     "本公司擬透過取得至偉科技股份有限公司之100%股權"),
    ("M0643", "大宇資訊股份有限公司", "share_seller", CD,
     "交易相對人：大宇資訊股份有限公司與公司之關係：董事長與本公司為同一人"),
    ("M0661", "源盛聚能源股份有限公司", "share_buyer", CD,
     "源盛聚能源股份有限公司5.:不適用"),
    ("M0679", "深圳兆祥貿易有限公司", "litigation_counterparty", CD,
     "1.法律事件之當事人:深圳兆祥貿易有限公司。"),
    ("M0733", "久禾光電股份有限公司", "litigation_counterparty", CD,
     "被告：久禾光電股份有限公司、王世岳先生"),
    ("M0751", "Together Computer Inc.", "investee", CD,
     "Together Computer Inc.特別股"),
    ("M0769", "ARK Semiconductor Inc.", "investee", CD,
     "公告本公司董事會通過投資ARK Semiconductor Inc."),
    ("M0787", "SiPearl SAS", "investee", CD,
     "代子公司Alchip Investment Inc.公告取得SiPearl SAS公司之股權"),
    ("M0805", "美國安堤格里斯公司(Entegris.Inc.)", "litigation_counterparty", CD,
     "原告:美國安堤格里斯公司(Entegris.Inc.)被告:家登精密工業股份有限公司"),
    ("M0823", "元隆電子(股)公司", "investee", CD,
     "代子公司台灣福雷電子公司公告董事會決議認購元隆電子(股)公司113年第一次私募普通股"),
    ("M0841", "晟德大藥廠股份有限公司", "litigation_counterparty", CD,
     "晟德大藥廠股份有限公司對本公司提起民事訴訟確認Risperidone委任開發協議之契約關係存在之上訴今日最高法院判決結果"),
    ("M0841", "晟德大藥廠股份有限公司", "contract_counterparty", "unknown",
     "晟德大藥廠股份有限公司對本公司提起民事訴訟確認Risperidone委任開發協議之契約關係存在之上訴今日最高法院判決結果"),
    ("M0859", "愛能視股份有限公司", "divested", CD,
     "公告本公司董事會決議處分愛能視股份有限公司普通股"),
    ("M0859", "能率網通(股)公司", "share_buyer", CD,
     "能率網通(股)公司，非關係人"),
    ("M0877", "邁達康網路事業股份有限公司", "acquirer_of", CD,
     "擬公開收購邁達康網路事業股份有限公司普通股"),
    ("M0895", "瑞展動能股份有限公司", "investee", CD,
     "公告本公司取得子公司瑞展動能股份有限公司股權"),
    ("M0895", "台灣三洋電機股份有限公司", "share_seller", CD,
     "交易相對人：台灣三洋電機股份有限公司 其與公司之關係：關係人"),
    ("M0895", "立錡科技股份有限公司", "share_seller", CD,
     "交易相對人：立錡科技股份有限公司其與公司之關係：關係人"),
    ("M0895", "福登開發科技有限公司", "share_seller", CD,
     "交易相對人：福登開發科技有限公司其與公司之關係：關係人"),
    ("M0913", "精湛光學科技股份有限公司", "acquired_by", PR,
     "本公司對精湛光學科技股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M0931", "允德實業股份有限公司", "investee", CD,
     "公告本公司董事會決議取得允德實業股份有限公司股權"),
    ("M0949", "Tower Partners Semiconductor Co., Ltd.", "investee", CD,
     "Tower Partners Semiconductor Co., Ltd.之普通股股票"),
    ("M0949", "Tower Semiconductor Ltd.", "share_seller", CD,
     "Tower Semiconductor Ltd. 非關係人"),
    ("M0949", "Tower Semiconductor Ltd.", "joint_venture_partner", "terminated",
     "Tower Semiconductor Ltd. 非關係人"),
    ("M0967", "Lambda, Inc.", "divested", CD,
     "代子公司和瑋投資股份有限公司公告董事會決議通過處分Lambda, Inc.股權"),
    ("M0985", "鴻翊國際股份有限公司", "investee", CD,
     "公告本公司認購鴻翊國際股份有限公司私募普通股"),
    ("M1003", "Omni Design Technologies, Inc.", "divested", CD,
     'Omni Design Technologies, Inc. ("Omni Design") 之特別股'),
    ("M1003", "Google LLC.", "share_buyer", CD,
     'Google LLC. ("Google")；與公司之關係：無'),
    ("M1021", "漢磊科技(股)公司", "investee", CD,
     "公告本公司董事會通過取得漢磊科技(股)公司私募普通股"),
    ("M1111", "NIL Technology ApS", "investee", CD,
     "公告本公司董事會通過收購丹麥公司NIL Technology ApS 股權"),
    ("M1111", "Invision Company Limited", "share_seller", CD,
     "Invision Company Limited; Bilenberg Invest ApS; Theodor Invest ApS"),
    ("M1111", "Bilenberg Invest ApS", "share_seller", CD,
     "Invision Company Limited; Bilenberg Invest ApS; Theodor Invest ApS"),
    ("M1111", "Theodor Invest ApS", "share_seller", CD,
     "Invision Company Limited; Bilenberg Invest ApS; Theodor Invest ApS"),
    ("M1129", "三雄精密工業股份有限公司", "investee", PR,
     "本公司股權投資三雄精密工業股份有限公司"),
    ("M1147", "兆軒建設股份有限公司", "investee", PR,
     "兆軒建設股份有限公司之普通股"),
    ("M1147", "永軒開發投資有限公司", "share_seller", PR,
     "永軒開發投資有限公司 董事長為同一人"),
    ("M1165", "台灣福雷電子股份有限公司", "acquired_by", PR,
     "本公司對台灣福雷電子股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1201", "Curious Holding Co., Ltd.", "acquirer_of", CD,
     "受讓股份標的公司：Curious Holding Co., Ltd.（下稱「Curious」）"),
    ("M1219", "海神光能股份有限公司", "litigation_counterparty", CD,
     "被告：海神光能股份有限公司"),
    ("M1237", "旺矽科技股份有限公司", "litigation_counterparty", CD,
     "被告：旺矽科技股份有限公司"),
    ("M1255", "生豐資本股份有限公司", "acquired_by", PR,
     "本公司對生豐資本股份有限公司、世豐一號資本股份有限公司、鑫祺多媒體股份有限公司及寶崴光學股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1255", "世豐一號資本股份有限公司", "acquired_by", PR,
     "本公司對生豐資本股份有限公司、世豐一號資本股份有限公司、鑫祺多媒體股份有限公司及寶崴光學股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1255", "鑫祺多媒體股份有限公司", "acquired_by", PR,
     "本公司對生豐資本股份有限公司、世豐一號資本股份有限公司、鑫祺多媒體股份有限公司及寶崴光學股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1255", "寶崴光學股份有限公司", "acquired_by", PR,
     "本公司對生豐資本股份有限公司、世豐一號資本股份有限公司、鑫祺多媒體股份有限公司及寶崴光學股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1273", "濾能股份有限公司", "investee", CD,
     "公告本公司取得濾能股份有限公司私募普通股"),
    ("M1291", "湖北三安光電有限公司", "litigation_counterparty", CD,
     "被上訴人：湖北三安光電有限公司"),
    ("M1291", "湖北三安光電有限公司", "contract_counterparty", "unknown",
     "自2021年1月11日至2021年9月16日，本公司與湖北三安光電有限公司簽訂系列合約"),
    ("M1309", "承傑有限公司", "litigation_counterparty", CD,
     "上訴人：承傑有限公司"),
    ("M1327", "長芯盛(武漢)科技股份有限公司", "divested", CD,
     "公告本公司處分長芯盛(武漢)科技股份有限公司之股權投資案"),
    ("M1327", "長芯博創科技股份有限公司", "share_buyer", CD,
     "長芯博創科技股份有限公司；非本公司之關係人"),
    ("M1345", "佳世達科技股份有限公司", "acquired_by", PR,
     "本公司對佳世達科技股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1363", "星星電力股份有限公司", "divested", CD,
     "星星電力股份有限公司普通股2.事實發生日"),
    ("M1381", "上海皿鎏數字科技有限公司", "investee", CD,
     "取得上海皿鎏數字科技有限公司100%股權"),
    ("M1381", "上海道珍商務咨詢有限公司", "share_seller", CD,
     "上海道珍商務咨詢有限公司、東台潤昆天禄股權投資合伙企業（有限合伙）、上海皿鎏投資管理有限公司"),
    ("M1381", "上海皿鎏投資管理有限公司", "share_seller", CD,
     "上海道珍商務咨詢有限公司、東台潤昆天禄股權投資合伙企業（有限合伙）、上海皿鎏投資管理有限公司"),
    ("M1399", "ECO INFINIC CO.,LTD", "divested", CD,
     "公告本公司董事會通過處分透過子公司間接持有泰國「ECO INFINIC CO.,LTD」公司全部股權案"),
    ("M1399", "City Guardian Limited", "share_buyer", CD,
     "交易相對人：City Guardian Limited與公司之關係：無"),
    ("M1417", "銘創投資股份有限公司", "litigation_counterparty", "unknown",
     "被告為沈家平、鄭詩靜及銘創投資股份有限公司"),
    ("M1417", "曜緯投資股份有限公司", "litigation_counterparty", "terminated",
     "因應和解，撤回對朱家緯及曜緯投資股份有限公司之起訴"),
    ("M1435", "意集設計股份有限公司", "contract_counterparty", CD,
     "契約相對人：意集設計股份有限公司與公司之關係：本公司之關係人"),
    ("M1453", "鉅鈺能源股份有限公司", "investee", CD,
     "鉅鈺能源股份有限公司普通股2"),
    ("M1453", "承洋物業股份有限公司", "share_seller", CD,
     "易相對人為承洋物業股份有限公司；該公司負責人為本公司董事長張安興"),
    ("M1471", "星河半導體股份有限公司", "investee", CD,
     "標的物之名稱：星河半導體股份有限公司"),
    ("M1489", "Sunrock Asset Management LLC", "investee", CD,
     "公告本公司董事會決議投資Sunrock Asset Management LLC之特別股"),
    ("M1507", "全宏生物科技股份有限公司", "litigation_counterparty", "unknown",
     "原告：全宏生物科技股份有限公司及統勝企業有限公司被告：本公司、昊通科技有限公司及其他廠商等共計14人"),
    ("M1507", "統勝企業有限公司", "litigation_counterparty", "unknown",
     "原告：全宏生物科技股份有限公司及統勝企業有限公司被告：本公司、昊通科技有限公司及其他廠商等共計14人"),
    ("M1525", "正道工業股份有限公司", "investee", CD,
     "公告本公司取得正道工業股份有限公司私募普通股"),
    ("M1543", "森啟股份有限公司", "acquired_by", PR,
     "本公司對森啟股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1579", "BKRF", "litigation_counterparty", "unknown",
     "對業主BKRF提起仲裁"),
    ("M1597", "燁茂實業股份有限公司", "divested", CD,
     "公告本公司董事會決議處分燁茂實業股份有限公司股票。"),
    ("M1597", "億威電子系統股份有限公司", "share_buyer", CD,
     "交易相對人:億威電子系統股份有限公司與公司之關係: 本公司之實質關係人"),
]


def main():
    recs = {}
    with open(IN, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                r = json.loads(line)
                recs[r["id"]] = r

    out, seen, fails = [], set(), []
    for rid, target, rel, status, quote in ROWS:
        problems = []
        r = recs.get(rid)
        if r is None:
            problems.append("unknown id")
        else:
            if rel not in RELATIONS:
                problems.append("bad relation")
            if status not in STATUSES:
                problems.append("bad status")
            if target not in quote:
                problems.append("target not in quote")
            if len(quote) > 200:
                problems.append("quote too long")
            if not (quote in (r["title"] or "") or quote in (r["text"] or "")):
                problems.append("quote not substring of title/text")
            key = (rid, target, rel)
            if key in seen:
                problems.append("duplicate")
            seen.add(key)
        if problems:
            fails.append((rid, target, rel, problems))
            continue
        out.append({"id": rid, "target": target, "relation": rel,
                    "status": status, "quote": quote})

    for f_ in fails:
        print("FAIL", f_, file=sys.stderr)

    with open(OUT, "w", encoding="utf-8") as f:
        for o in out:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")

    ids_with_rows = {o["id"] for o in out}
    zero = sorted(set(recs) - ids_with_rows)
    print("input records:", len(recs))
    print("rows written:", len(out))
    print("failed rows:", len(fails))
    print("records with zero rows:", len(zero), zero)


if __name__ == "__main__":
    main()
