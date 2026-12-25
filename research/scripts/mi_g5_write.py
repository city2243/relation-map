import json, sys

IN = "/tmp/claude-0/s/701532693709/scratchpad/mi_in/g5.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi_out/g5.jsonl"

# (id, target, relation, status, quote)
ROWS = [
    ("M0022", "神達控股股份有限公司", "investee", "completed_or_decided", "神達控股股份有限公司 普通股"),
    ("M0040", "台塑新智能科技股份有限公司", "investee", "completed_or_decided", "台塑新智能科技股份有限公司股權"),
    ("M0058", "台化麥電再生能源股份有限公司", "investee", "completed_or_decided", "台化麥電再生能源股份有限公司股權"),
    ("M0076", "金雨企業股份有限公司", "investee", "completed_or_decided", "金雨企業股份有限公司（下稱「金雨公司」）私募普通股"),
    ("M0094", "大和投資有限公司", "acquired_by", "proposed", "公開收購人:大和投資有限公司"),
    ("M0112", "裕國冷凍冷藏股份有限公司", "acquirer_of", "completed_or_decided", "裕國冷凍冷藏股份有限公司(以下簡稱「裕國公司」或「被收購公司」)"),
    ("M0130", "東正投資顧問股份有限公司", "litigation_counterparty", "completed_or_decided", "相對人 東正投資顧問股份有限公司"),
    ("M0148", "偉訊股份有限公司", "acquirer_of", "completed_or_decided", "偉訊股份有限公司(以下簡稱「偉訊」)泛揚股份有限公司(以下簡稱「泛揚」)"),
    ("M0148", "泛揚股份有限公司", "acquirer_of", "completed_or_decided", "偉訊股份有限公司(以下簡稱「偉訊」)泛揚股份有限公司(以下簡稱「泛揚」)"),
    ("M0166", "凱撒衛浴股份有限公司", "acquirer_of", "completed_or_decided", "公開發行公司名稱:凱撒衛浴股份有限公司"),
    ("M0202", "ACT Genomics Holdings Company Limited", "investee", "completed_or_decided", "ACT Genomics Holdings Company Limited 普通股"),
    ("M0202", "Prenetics Global Limited", "share_seller", "completed_or_decided", "交易相對人：Prenetics Global Limited; Hotung Venture Capital Corporation"),
    ("M0202", "Canon Medical Systems Corporation", "share_seller", "completed_or_decided", "Canon Medical Systems Corporation; Integrated Asset Management (Asia) Limited"),
    ("M0202", "BAG Diagnostics GmbH", "share_seller", "completed_or_decided", "Lucky Ventures Capital Limited; BAG Diagnostics GmbH; Empire Partners Investments Limited"),
    ("M0220", "Smart Mobility SJSC", "investee", "completed_or_decided", "Smart Mobility SJSC (名稱待主管機關正式核准);普通股"),
    ("M0238", "Full Bonus International Limited", "divested", "completed_or_decided", "Full Bonus International Limited；普通股"),
    ("M0238", "eCMMS Precision Singapore Pte. Ltd.", "share_buyer", "completed_or_decided", "eCMMS Precision Singapore Pte. Ltd.；關聯公司"),
    ("M0256", "EMP Auto sp. z o. o.", "investee", "proposed", "EMP Auto sp. z o. o.；普通股"),
    ("M0274", "芝浦電子(Shibaura Electronics Co., Ltd)", "acquirer_of", "proposed", "芝浦電子(Shibaura Electronics Co., Ltd)"),
    ("M0292", "Anthropic, PBC", "investee", "proposed", "Anthropic, PBC"),
    ("M0310", "Eastech Holding Limited (東科控股股份有限公司)", "investee", "completed_or_decided", "Eastech Holding Limited (東科控股股份有限公司)共計約35%之股權"),
    ("M0310", "Above Vantage Limited", "investee", "completed_or_decided", "擬取得Above Vantage Limited（高優有限公司，以下簡稱「高優」）100%股權"),
    ("M0310", "Ace Achiever Group Limited", "share_seller", "completed_or_decided", "交易相對人：Ace Achiever Group Limited非關係人"),
    ("M0328", "ZT Group Int’l,Inc", "divested", "proposed", "超微半導體收購ZT Group Int’l,Inc本公司擬同意簽署"),
    ("M0328", "超微半導體(AMD)", "share_buyer", "proposed", "超微半導體(AMD)，非關係人"),
    ("M0346", "華映科技(集團)股份有限公司", "litigation_counterparty", "completed_or_decided", "被申請人：華映科技(集團)股份有限公司"),
    ("M0364", "喬鼎資訊(股)公司", "investee", "proposed", "參與喬鼎資訊(股)公司私募案"),
    ("M0382", "亮崴電力股份有限公司", "investee", "completed_or_decided", "本公司決議取得亮崴電力股份有限公司 100% 之股權"),
    ("M0382", "雲豹能源科技股份有限公司", "share_seller", "completed_or_decided", "交易相對人:雲豹能源科技股份有限公司 / 馥諾資本股份有限公司"),
    ("M0382", "馥諾資本股份有限公司", "share_seller", "completed_or_decided", "交易相對人:雲豹能源科技股份有限公司 / 馥諾資本股份有限公司"),
    ("M0400", "敦泰電子股份有限公司", "litigation_counterparty", "unknown", "被告：敦泰電子股份有限公司、英屬開曼群島商FOCALTECH ELECTRONICS, LTD."),
    ("M0400", "英屬開曼群島商FOCALTECH ELECTRONICS, LTD.", "litigation_counterparty", "unknown", "英屬開曼群島商FOCALTECH ELECTRONICS, LTD.、英屬開曼群島商FOCALTECH SYSTEMS, LTD."),
    ("M0400", "英屬開曼群島商FOCALTECH SYSTEMS, LTD.", "litigation_counterparty", "unknown", "英屬開曼群島商FOCALTECH SYSTEMS, LTD."),
    ("M0418", "TOREX VIETNAM SEMICONDUCTOR CO.,LTD.", "investee", "completed_or_decided", "TOREX VIETNAM SEMICONDUCTOR CO.,LTD.95%股權"),
    ("M0418", "TOREX SEMICONDUCTOR LTD.", "share_seller", "completed_or_decided", "交易相對人：TOREX SEMICONDUCTOR LTD."),
    ("M0472", "長榮航勤(股)公司", "investee", "proposed", "長榮航勤(股)公司股權長榮空廚(股)公司股權長榮空運倉儲(股)公司股權"),
    ("M0472", "長榮空廚(股)公司", "investee", "proposed", "長榮航勤(股)公司股權長榮空廚(股)公司股權長榮空運倉儲(股)公司股權"),
    ("M0472", "長榮空運倉儲(股)公司", "investee", "proposed", "長榮航勤(股)公司股權長榮空廚(股)公司股權長榮空運倉儲(股)公司股權"),
    ("M0472", "長榮國際(股)公司", "share_seller", "proposed", "長榮國際(股)公司，為本公司之關係人"),
    ("M0490", "Freshtea Japan株式會社", "investee", "proposed", "Freshtea Japan株式會社 股票"),
    ("M0490", "京王電鐵株式會社", "share_seller", "proposed", "交易相對人：京王電鐵株式會社"),
    ("M0508", "南港國際一股份有限公司", "investee", "completed_or_decided", "南港國際一股份有限公司普通股"),
    ("M0526", "ACP Barite Investment L.P.", "divested", "completed_or_decided", "ACP Barite Investment L.P.；股權"),
    ("M0544", "PT KGI Sekuritas Indonesia", "divested", "completed_or_decided", "PT KGI Sekuritas Indonesia 99%普通股股權"),
    ("M0544", "Haitong International Asset Management Limited", "share_buyer", "completed_or_decided", "交易相對人：Haitong International Asset Management Limited"),
    ("M0562", "臺灣證券交易所股份有限公司", "investee", "completed_or_decided", "臺灣證券交易所股份有限公司普通股"),
    ("M0562", "臺灣化學纖維股份有限公司", "share_seller", "completed_or_decided", "(1)交易相對人：臺灣化學纖維股份有限公司"),
    ("M0580", "台灣風能投資股份有限公司", "investee", "completed_or_decided", "台灣風能投資股份有限公司普通股"),
    ("M0598", "Anthropic, PBC", "investee", "proposed", "Anthropic, PBC之普通股"),
    ("M0616", '\uf766\uf793\uf78e\uf6f3\uf760\uf790\uf79c（Brangista Solution)', "investee", "completed_or_decided", '\uf766\uf793\uf78e\uf6f3\uf760\uf790\uf79c（Brangista Solution)普通股'),
    ("M0634", "WT Morrihan Investment Limited", "investee", "completed_or_decided", "新設立之子公司WT Morrihan Investment Limited"),
    ("M0634", "茂宣", "joint_venture_partner", "completed_or_decided", "(2)茂宣交易單位數量：普通股49股"),
    ("M0652", "KKCompany Technologies Inc.", "investee", "completed_or_decided", "KKCompany Technologies Inc.(簡稱KKT)普通股"),
    ("M0652", "KKCulture Inc.", "investee", "completed_or_decided", "KKCulture Inc.(簡稱KKC)普通股"),
    ("M0670", "超炫科技股份有限公司", "investee", "completed_or_decided", "超炫科技股份有限公司普通股"),
    ("M0688", "龍鋒企業股份有限公司", "merger_party", "completed_or_decided", "被分割公司，龍鋒企業股份有限公司"),
    ("M0706", "4DIVINITY PTE. LTD", "investee", "completed_or_decided", "4DIVINITY PTE. LTD普通股"),
    ("M0724", "萬年清公司", "acquirer_of", "completed_or_decided", "擬公開收購標的公司(下稱「萬年清公司」或「被收購公司」)普通股"),
    ("M0760", "嘉基科技股份有限公司", "investee", "completed_or_decided", "嘉基科技股份有限公司普通股"),
    ("M0778", "中華碩銓科技股份有限公司", "litigation_counterparty", "completed_or_decided", "被告：中華碩銓科技股份有限公司"),
    ("M0796", "ITH Corporation", "investee", "completed_or_decided", "董事會決議由本公司間接取得ITH Corporation共計23.83%股權"),
    ("M0796", "Preeminent Investments Holding Limited", "share_seller", "completed_or_decided", "賣方為Preeminent Investments Holding Limited、MCD I Investments Limited、Pyrope Holdings Limited"),
    ("M0796", "MCD I Investments Limited", "share_seller", "completed_or_decided", "賣方為Preeminent Investments Holding Limited、MCD I Investments Limited、Pyrope Holdings Limited"),
    ("M0796", "Pyrope Holdings Limited", "share_seller", "completed_or_decided", "賣方為Preeminent Investments Holding Limited、MCD I Investments Limited、Pyrope Holdings Limited"),
    ("M0814", "華經資訊企業股份有限公司", "acquirer_of", "completed_or_decided", "華經資訊企業股份有限公司（下稱「華經公司」或「被收購公司」）"),
    ("M0850", "鼎祐健康事業股份有限公司", "acquired_by", "proposed", "公開收購人:鼎祐健康事業股份有限公司與臺北作想股份有限公司"),
    ("M0850", "臺北作想股份有限公司", "acquired_by", "proposed", "公開收購人:鼎祐健康事業股份有限公司與臺北作想股份有限公司"),
    ("M0868", "Pfizer Inc.", "litigation_counterparty", "terminated", "原告：Pfizer Inc. 被告：友霖生技醫藥股份有限公司"),
    ("M0886", "Mobility Technology Group Inc.", "investee", "completed_or_decided", "(1)標的物之名稱：Mobility Technology Group Inc."),
    ("M0904", "富騰國際實業股份有限公司", "investee", "proposed", "富騰國際實業股份有限公司普通股"),
    ("M0922", "廣東省第二人民醫院", "litigation_counterparty", "unknown", "原告/被告：廣東省第二人民醫院"),
    ("M0940", "台鋼建設事業股份有限公司", "investee", "completed_or_decided", "台鋼建設事業股份有限公司(原鴻翊國際股份有限公司)私募普通股"),
    ("M0958", "ScaleFlux International", "divested", "completed_or_decided", "ScaleFlux International之特別股"),
    ("M0976", "淮安晟新園區管理有限公司", "investee", "completed_or_decided", "標的公司：淮安晟新園區管理有限公司(以下簡稱「晟新公司」)"),
    ("M0976", "淮安嘉維實業發展有限公司", "share_seller", "completed_or_decided", "淮安嘉維實業發展有限公司(以下簡稱「嘉維公司」)"),
    ("M0994", "遠傳電信股份有限公司系統整合分公司", "litigation_counterparty", "completed_or_decided", "被上訴人:遠傳電信股份有限公司系統整合分公司"),
    ("M1012", "寶聯光學(股)公司", "investee", "proposed", "寶聯光學(股)公司普通股"),
    ("M1012", "元捷國際(股)", "share_seller", "proposed", "交易相對人及其與公司之關係（交易相對人如屬自然人，且非公司之關係人者，得免揭露其姓名）:元捷國際(股):"),
    ("M1012", "寶島電子(股)", "share_seller", "proposed", "寶島電子(股):寶島電子(股)為本公司法人董事。"),
    ("M1012", "寶島投資開發(股)", "share_seller", "proposed", "寶島投資開發(股):本公司董事陳劉惠鈺為寶島投資開發(股)董事長。"),
    ("M1012", "寶島家電(股)", "share_seller", "proposed", "寶島家電(股):本公司董事陳劉惠鈺為寶島投資開發(股)董事。"),
    ("M1048", "WESTERN UNION FINANCIAL SERVICES, INC.", "litigation_counterparty", "terminated", "(2)被告:WESTERN UNION FINANCIAL SERVICES, INC.(以下簡稱「WU公司」)及 SOUTH SEAS DATA LLC"),
    ("M1048", "SOUTH SEAS DATA LLC", "litigation_counterparty", "terminated", "(2)被告:WESTERN UNION FINANCIAL SERVICES, INC.(以下簡稱「WU公司」)及 SOUTH SEAS DATA LLC"),
    ("M1066", "昊軒電業股份有限公司", "divested", "completed_or_decided", "昊軒電業股份有限公司股權"),
    ("M1066", "兆明科技股份有限公司", "share_buyer", "completed_or_decided", "兆明科技股份有限公司；關係人"),
    ("M1084", "競億電子（泰國）有限公司", "divested", "completed_or_decided", "競億電子（泰國）有限公司100%股權"),
    ("M1084", "Victory Giant Technology (Singapore) Pte. Ltd.", "share_buyer", "completed_or_decided", "Victory Giant Technology (Singapore) Pte. Ltd. （90%）Pole Star Limited （10%）"),
    ("M1084", "Pole Star Limited", "share_buyer", "completed_or_decided", "Victory Giant Technology (Singapore) Pte. Ltd. （90%）Pole Star Limited （10%）"),
    ("M1102", "國巨股份有限公司", "acquired_by", "proposed", "公開收購人:國巨股份有限公司"),
    ("M1120", "全球數位媒體股份有限公司", "litigation_counterparty", "completed_or_decided", "被上訴人 全球數位媒體股份有限公司"),
    ("M1138", "臺灣期貨交易所股份有限公司", "divested", "proposed", "臺灣期貨交易所股份有限公司(以下簡稱「期交所」)普通股"),
    ("M1138", "臺灣證券交易所股份有限公司", "share_buyer", "proposed", "臺灣證券交易所股份有限公司、臺灣集中保管結算所股份有限公司、財團法人中華民國證券櫃檯買賣中心"),
    ("M1138", "臺灣集中保管結算所股份有限公司", "share_buyer", "proposed", "臺灣證券交易所股份有限公司、臺灣集中保管結算所股份有限公司、財團法人中華民國證券櫃檯買賣中心"),
    ("M1192", "AOP Orphan Pharmaceuticals GmbH", "litigation_counterparty", "unknown", "相對人：AOP Orphan Pharmaceuticals GmbH（簡稱AOP公司）"),
    ("M1210", "Sawai America Holding,Inc.", "investee", "proposed", "取得Sawai America Holding,Inc. (下稱SAH)"),
    ("M1210", "Sawai America LLC", "investee", "proposed", "包含SAH直接持有80%之Sawai America LLC(下稱SAL)"),
    ("M1210", "Sawai Group Holdings Co., Ltd.", "share_seller", "proposed", "交易相對人：Sawai Group Holdings Co., Ltd.及Sumitomo Corporation of America"),
    ("M1210", "Sumitomo Corporation of Americas", "share_seller", "proposed", "以及向Sumitomo Corporation of Americas取得SAL 20%之權益"),
    ("M1228", "先進光電科技股份有限公司", "litigation_counterparty", "completed_or_decided", "原告：先進光電科技股份有限公司"),
    ("M1246", "英屬開曼群島商IIH Strategic GP, Inc.", "litigation_counterparty", "terminated", "英屬開曼群島商IIH Strategic GP, Inc. 相對人（即債務人）：本公司"),
    ("M1264", "斐成開發科技股份有限公司", "acquired_by", "proposed", "公開收購人:斐成開發科技股份有限公司和世紀民生科技股份有限公司"),
    ("M1264", "世紀民生科技股份有限公司", "acquired_by", "proposed", "公開收購人:斐成開發科技股份有限公司和世紀民生科技股份有限公司"),
    ("M1282", "奇邑科技股份有限公司", "investee", "completed_or_decided", "(2)奇邑科技股份有限公司 (以下簡稱: 奇邑) 普通股股權"),
    ("M1282", "神雋股份有限公司", "divested", "completed_or_decided", "(1)神雋股份有限公司 (以下簡稱：神雋) 普通股股權"),
    ("M1300", "益創四創業投資股份有限公司", "investee", "completed_or_decided", "益創四創業投資股份有限公司"),
    ("M1318", "敦品創新柒號工學電資股份有限公司", "investee", "completed_or_decided", "敦品創新柒號工學電資股份有限公司"),
    ("M1336", "眾意能源股份有限公司", "investee", "completed_or_decided", "眾意能源股份有限公司之股權"),
    ("M1354", "聯碩光學應用材料股份有限公司", "litigation_counterparty", "unknown", "原告：聯碩光學應用材料股份有限公司"),
    ("M1372", "天瑛股份有限公司", "investee", "completed_or_decided", "天瑛股份有限公司普通股"),
    ("M1390", "義隆電子股份有限公司", "litigation_counterparty", "unknown", "原告:義隆電子股份有限公司被告:奕力科技股份有限公司及碩望科技股份有限公司"),
    ("M1408", "Naddic Games Co.,Ltd.", "investee", "completed_or_decided", "Naddic Games Co.,Ltd.普通股"),
    ("M1408", "CHANGCHANG PARTNERS Co. Ltd.", "share_seller", "completed_or_decided", "CHANGCHANG PARTNERS Co. Ltd.,及自然人11位"),
    ("M1426", "聯發科技股份有限公司", "contract_counterparty", "completed_or_decided", "聯發科技股份有限公司及MediaTek Singapore Pte. Ltd. ;關係人"),
    ("M1426", "MediaTek Singapore Pte. Ltd.", "contract_counterparty", "completed_or_decided", "聯發科技股份有限公司及MediaTek Singapore Pte. Ltd. ;關係人"),
    ("M1444", "恩雋股份有限公司", "investee", "completed_or_decided", "標的物之名稱：恩雋股份有限公司(下稱恩雋)"),
    ("M1462", "臺灣希望創新(股)公司", "investee", "completed_or_decided", "臺灣希望創新(股)公司為本公司轉投資公司,持股率30%"),
    ("M1480", "藍新科技股份有限公司", "divested", "completed_or_decided", "藍新科技股份有限公司普通股"),
    ("M1480", "福臨投資有限公司", "share_buyer", "completed_or_decided", "交易相對人:福臨投資有限公司詠富創業投資股份有限公司"),
    ("M1480", "詠富創業投資股份有限公司", "share_buyer", "completed_or_decided", "交易相對人:福臨投資有限公司詠富創業投資股份有限公司"),
    ("M1498", "達振能源股份有限公司", "acquirer_of", "proposed", "取得達振能源股份有限公司百分之百股份"),
    ("M1534", "德欣先進股份有限公司", "investee", "proposed", "德欣先進股份有限公司股權"),
    ("M1552", "程泰機械股份有限公司", "acquired_by", "proposed", "公開收購人:程泰機械股份有限公司"),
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

    allowed_rel = {"investee", "divested", "share_seller", "share_buyer", "acquirer_of",
                   "acquired_by", "merger_party", "joint_venture_partner",
                   "contract_counterparty", "litigation_counterparty"}
    allowed_status = {"completed_or_decided", "proposed", "terminated", "unknown"}

    out, seen, dropped = [], set(), []
    for rid, target, rel, status, quote in ROWS:
        problems = []
        r = recs.get(rid)
        if r is None:
            problems.append("unknown id")
        else:
            src = r["title"] + "\n" + r["text"]
            if quote not in src:
                problems.append("quote not substring of title/text")
            if target not in quote:
                problems.append("target not in quote")
        if len(quote) > 200:
            problems.append("quote too long")
        if rel not in allowed_rel:
            problems.append("bad relation")
        if status not in allowed_status:
            problems.append("bad status")
        key = (rid, target, rel)
        if key in seen:
            problems.append("duplicate")
        if problems:
            dropped.append((rid, target, rel, problems))
            continue
        seen.add(key)
        out.append({"id": rid, "target": target, "relation": rel,
                    "status": status, "quote": quote})

    with open(OUT, "w", encoding="utf-8") as f:
        for row in out:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    with_rows = {row["id"] for row in out}
    zero = sorted(set(recs) - with_rows)
    print("input records:", len(recs))
    print("rows written:", len(out))
    print("records with zero rows:", len(zero), zero)
    print("dropped rows:", len(dropped))
    for d in dropped:
        print("  DROPPED", d)


if __name__ == "__main__":
    main()
