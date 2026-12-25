import json, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN = f"{BASE}/mi_in/g8.jsonl"
OUT = f"{BASE}/mi_out/g8.jsonl"

RELS = {"investee", "divested", "share_seller", "share_buyer", "acquirer_of",
        "acquired_by", "merger_party", "joint_venture_partner",
        "contract_counterparty", "litigation_counterparty"}
STATS = {"completed_or_decided", "proposed", "terminated", "unknown"}

C = "completed_or_decided"
P = "proposed"
T = "terminated"
U = "unknown"

# (id, target, relation, status, quote) -- judgments made by reading each record
ROWS = [
    ("M0007", "鼎豐參號投資股份有限公司", "investee", C, "公告本公司參與投資鼎豐參號投資股份有限公司"),
    ("M0025", "望德斯國際股份有限公司", "investee", C, "公告本公司董事會通過取得望德斯國際股份有限公司30%股權案"),
    ("M0043", "富邦智能運算股份有限公司", "investee", C, "公告本公司擬參與富邦智能運算股份有限公司現金增資"),
    ("M0061", "亞東石化股份有限公司", "investee", C, "本公司公告董事會決議現金增資亞東石化股份有限公司股權"),
    ("M0079", "聚泰環保材料科技股份有限公司", "divested", C, "公告一年內本公司處分聚泰環保材料科技股份有限公司股票達本公司實收資本額百分之二十以上"),
    ("M0097", "VARROCCORP HOLDING BV", "share_seller", C, "代子公司BESTE MOTOR CO., LTD.公告購買VARROCCORP HOLDING BV所持有之合資公司股權"),
    ("M0151", "湖北榮成再生科技有限公司", "investee", C, "代重要子公司平湖榮成公告董事會決議增資湖北榮成再生科技有限公司"),
    ("M0169", "世紀樺欣風能(股)公司", "investee", C, "公告本公司董事會決議參加關係企業世紀樺欣風能(股)公司現金增資"),
    ("M0187", "納智捷汽車股份有限公司", "investee", C, "公告本公司董事會決議取得納智捷汽車股份有限公司股權"),
    ("M0187", "裕隆汽車製造股份有限公司", "share_seller", C, "裕隆汽車製造股份有限公司；本公司之關係人"),
    ("M0205", "Delta Controls Germany GmbH", "investee", C, "(補充公告)本公司代子公司DIH公告取得Delta Controls Germany GmbH股權"),
    ("M0223", "ZF Foxconn Chassis Modules GmbH", "investee", C, "代子公司Foxconn EV Netherlands Axle System B.V.公告取得ZF Foxconn Chassis Modules GmbH特別股"),
    ("M0259", "ZF Foxconn Chassis Modules GmbH", "investee", C, "代子公司Foxconn EV Netherlands Axle System B.V.公告取得ZF Foxconn Chassis Modules GmbH特別股"),
    ("M0277", "芝浦電子(Shibaura Electronics)", "acquirer_of", C, "公告本公司調整對日本上市公司芝浦電子(Shibaura Electronics)之收購價格與日期"),
    ("M0295", "Omni Design Technologies, Inc.", "divested", C, 'Omni Design Technologies, Inc. ("Omni Design") 之特別股'),
    ("M0295", "Google LLC", "share_buyer", C, 'Google LLC. ("Google")'),
    ("M0313", "晁明電業(股)公司", "investee", C, "儲能案場特殊目的項目公司現金增資普通股如下：晁明電業(股)公司、昊升(股)公司、昊煜電業(股)公司及昊升三號(股)公司"),
    ("M0313", "昊升(股)公司", "investee", C, "儲能案場特殊目的項目公司現金增資普通股如下：晁明電業(股)公司、昊升(股)公司、昊煜電業(股)公司及昊升三號(股)公司"),
    ("M0313", "昊煜電業(股)公司", "investee", C, "儲能案場特殊目的項目公司現金增資普通股如下：晁明電業(股)公司、昊升(股)公司、昊煜電業(股)公司及昊升三號(股)公司"),
    ("M0313", "昊升三號(股)公司", "investee", C, "儲能案場特殊目的項目公司現金增資普通股如下：晁明電業(股)公司、昊升(股)公司、昊煜電業(股)公司及昊升三號(股)公司"),
    ("M0331", "ZT Group Int’l,Inc", "divested", C, "超微半導體收購ZT Group Int’l,Inc本公司擬同意簽署該股份購買協議Joinder Agreement加入賣方"),
    ("M0331", "超微半導體(AMD)", "share_buyer", C, "超微半導體(AMD)，非關係人"),
    ("M0349", "Rigetti Computing, Inc.", "investee", C, "Rigetti Computing, Inc.；普通股"),
    ("M0367", "補丁科技股份有限公司", "divested", C, "本公司董事會決議處分補丁科技股份有限公司普通股"),
    ("M0385", "喵皇科技股份有限公司", "share_buyer", C, "喵皇科技股份有限公司"),
    ("M0403", "敦泰電子股份有限公司", "litigation_counterparty", C, "被告：敦泰電子股份有限公司、英屬開曼群島商FOCALTECH ELECTRONICS, LTD.、英屬開曼群島商FOCALTECH SYSTEMS, LTD."),
    ("M0403", "英屬開曼群島商FOCALTECH ELECTRONICS, LTD.", "litigation_counterparty", C, "被告：敦泰電子股份有限公司、英屬開曼群島商FOCALTECH ELECTRONICS, LTD.、英屬開曼群島商FOCALTECH SYSTEMS, LTD."),
    ("M0403", "英屬開曼群島商FOCALTECH SYSTEMS, LTD.", "litigation_counterparty", C, "被告：敦泰電子股份有限公司、英屬開曼群島商FOCALTECH ELECTRONICS, LTD.、英屬開曼群島商FOCALTECH SYSTEMS, LTD."),
    ("M0439", "甲山林建設股份有限公司", "joint_venture_partner", C, "甲山林建設股份有限公司非關係人"),
    ("M0475", "Hitachi, Ltd.", "contract_counterparty", C, "Hitachi, Ltd.(株式會社日立製作所)"),
    ("M0493", "翰林國際企業股份有限公司", "investee", C, "公告本公司董事會決議通過投資翰林國際企業股份有限公司股權"),
    ("M0511", "富裔實業股份有限公司", "joint_venture_partner", C, "富裔實業股份有限公司，非利害關係人"),
    ("M0529", "富邦智能運算股份有限公司", "investee", C, "富邦金控代子公司富邦人壽公告參與富邦智能運算股份有限公司現金增資"),
    ("M0547", "United Stables Limited", "investee", C, "代子公司開發資本所屬之GM公告董事會決議投資United Stables Limited"),
    ("M0565", "新光金融控股股份有限公司", "merger_party", C, "台新金控公告董事會決議與新光金融控股股份有限公司合併"),
    ("M0583", "星耀二號能源股份有限公司", "investee", C, "代台灣人壽保險(股)公司公告決議參與設立星耀二號能源股份有限公司"),
    ("M0601", "ABZBRIDGE Corporation", "divested", C, "ABZBRIDGE Corporation 普通股 10,000股"),
    ("M0637", "蘇州群策科技有限公司", "divested", C, "本公司代重要子公司UNIMICRON HOLDING LIMITED公告出售蘇州群策科技有限公司股權之相關資料"),
    ("M0637", "UniMeta Capital Holding Ltd.", "share_buyer", C, "UniMeta Capital Holding Ltd.，同為蘇州群策科技有限公司既有股東"),
    ("M0655", "精誠資訊股份有限公司", "acquirer_of", C, "被收購有價證券之公開發行公司名稱:精誠資訊股份有限公司"),
    ("M0673", "SD Global Vietnam Limited Liability Company", "investee", C, "(補充公告)114/4/22董事會決議購買 SD Global Vietnam Limited Liability Company 股權"),
    ("M0673", "Ryukil CNS Co., Ltd.", "share_seller", C, "Ryukil CNS Co., Ltd.；非關係人"),
    ("M0691", "元鈦科技(股)公司", "investee", C, "公告本公司取得元鈦科技(股)公司普通股"),
    ("M0709", "KONST Co., LIMITED", "investee", C, "公告本公司董事會決議投資KONST Co., LIMITED普通股"),
    ("M0745", "Pioneer Corporation", "acquirer_of", C, "代重要子公司CarUX Holding Limited公告擬取得Pioneer Corporation 100%股份"),
    ("M0745", "WINDCREST LIMITED", "share_seller", C, "交易相對人：WINDCREST LIMITED"),
    ("M0763", "原廣科技股份有限公司", "divested", C, "修正處分子公司原廣科技股份有限公司股權"),
    ("M0763", "君泓科技有限公司", "share_buyer", C, "君泓科技有限公司"),
    ("M0781", "瀚泰能源股份有限公司", "investee", C, "公告本公司擬認購關係人瀚泰能源股份有限公司甲種可轉換累積特別股"),
    ("M0799", "美國安堤格里斯公司(Entegris, Inc.)", "litigation_counterparty", T, "美國安堤格里斯公司(Entegris, Inc.)，原於112年9月以我司為被告"),
    ("M0835", "環宇通訊半導體控股(股)公司", "investee", C, "代子公司晶元光電(股)公司公告向關係人隆利投資(股)公司取得環宇通訊半導體控股(股)公司私募普通股"),
    ("M0835", "隆利投資(股)公司", "share_seller", C, "代子公司晶元光電(股)公司公告向關係人隆利投資(股)公司取得環宇通訊半導體控股(股)公司私募普通股"),
    ("M0853", "世紀民生科技股份有限公司", "acquired_by", P, "公開收購人:世紀民生科技股份有限公司及星雲電腦股份有限公司"),
    ("M0853", "星雲電腦股份有限公司", "acquired_by", P, "公開收購人:世紀民生科技股份有限公司及星雲電腦股份有限公司"),
    ("M0871", "睿邑生物科技股份有限公司", "divested", C, "本公司補公告處分子公司睿邑生物科技股份有限公司股權"),
    ("M0871", "億代富國際股份有限公司", "share_buyer", C, "億代富國際股份有限公司"),
    ("M0907", "學禾國際文化事業股份有限公司", "litigation_counterparty", C, "原告:學禾國際文化事業股份有限公司（下稱學禾公司）"),
    ("M0925", "健亞生物科技(股)公司", "divested", C, "以健亞生物科技(股)公司普通股股票轉換易威生醫科技(股)公司新發行之普通股"),
    ("M0925", "易威生醫科技(股)公司", "share_buyer", C, "以健亞生物科技(股)公司普通股股票轉換易威生醫科技(股)公司新發行之普通股"),
    ("M0925", "易威生醫科技(股)公司", "investee", C, "交易相對人：易威生醫科技(股)公司"),
    ("M0943", "耀聖資訊科技股份有限公司", "investee", C, "公告本公司董事會通過投資耀聖資訊科技股份有限公司股權"),
    ("M0961", "昆山凱樂興電子有限公司", "divested", C, "(補充公告)代凱達電子（昆山）有限公司公告處分昆山凱樂興電子有限公司股權"),
    ("M0961", "昆山嘉航資產管理有限公司", "share_buyer", C, "交易相對人：昆山嘉航資產管理有限公司"),
    ("M0979", "誠拓興業股份有限公司", "acquired_by", P, "公開收購人:誠拓興業股份有限公司"),
    ("M0997", "Techpoint,Inc.", "acquirer_of", C, "本公司通過擬透過100%持股之子公司Apex Merger Sub Inc.以現金對價取得美國公司Techpoint,Inc.100% 股權"),
    ("M1015", "星雲電腦股份有限公司", "acquirer_of", C, "公告董事會決議公開收購星雲電腦股份有限公司普通股股份案。"),
    ("M1033", "聯崴生技股份有限公司", "investee", C, "公告本公司董事會決議通過取得聯崴生技股份有限公司100%股權案"),
    ("M1033", "宇博控股股份有限公司", "share_seller", C, "宇博控股股份有限公司；與本公司關係:無"),
    ("M1051", "宏易創新國際股份有限公司", "investee", C, "宏易創新國際股份有限公司私募普通股有價證券"),
    ("M1069", "昊儒電業股份有限公司", "investee", C, "代子公司中租迪和、合迪及仲信其共同子公司仲昱電業股份有限公司公告取得昊儒電業股份有限公司35%股權"),
    ("M1069", "宏碁股份有限公司", "share_seller", C, "宏碁股份有限公司；關係人"),
    ("M1087", "台灣光罩股份有限公司", "investee", C, "代子公司光揚曜投資股份有限公司公告參與台灣光罩股份有限公司私募現金增資"),
    ("M1123", "全球數位媒體股份有限公司", "litigation_counterparty", U, "全球數位媒體股份有限公司對本公司及子公司追加114年頻道授權費用訴訟一事"),
    ("M1141", "兆軒建設股份有限公司", "investee", P, "公告本公司董事會決議擬投資兆軒建設股份有限公司"),
    ("M1159", "LA PUNTA S.R.L.", "acquirer_of", C, "本公司公告通過義大利子公司Hu Lane Associate Europe S.r.l.,取得LA PUNTA S.R.L.80%股權之收購案"),
    ("M1177", "合肥矽邁微電子科技有限公司", "divested", C, "代子公司矽力杰半導體技術(杭州)及矽力杰半導體技術(香港)有限公司公告處分合肥矽邁微電子科技有限公司"),
    ("M1195", "新代科技股份有限公司", "investee", C, "公告本公司董事會決議參與新代科技股份有限公司現金增資認股案"),
    ("M1213", "Pyros Pharmaceuticals Inc.", "acquirer_of", C, "代子公司Bora Pharmaceutical Holdings, Inc.公告收購Pyros Pharmaceuticals Inc.之全數普通股股權"),
    ("M1231", "先進光電科技股份有限公司", "litigation_counterparty", U, "原告：先進光電科技股份有限公司被告：久禾光電股份有限公司、王世岳先生"),
    ("M1249", "永裕生醫材料股份有限公司", "litigation_counterparty", C, "被告/第三審上訴人：永裕生醫材料股份有限公司"),
    ("M1267", "漢民測試系統(股)公司", "investee", C, "本公司董事會決議取得漢民測試系統(股)公司普通股"),
    ("M1285", "奇邑科技股份有限公司", "divested", C, "(1)奇邑科技股份有限公司 (以下簡稱: 奇邑公司) 普通股股權"),
    ("M1285", "神雋股份有限公司", "share_buyer", C, "(2)神雋股份有限公司 (以下簡稱：神雋公司) 普通股股權"),
    ("M1285", "神雋股份有限公司", "investee", C, "(2)神雋股份有限公司 (以下簡稱：神雋公司) 普通股股權"),
    ("M1303", "承傑有限公司", "litigation_counterparty", C, "原告：承傑有限公司(下稱承傑公司)被告：本公司"),
    ("M1321", "睛航生物醫學股份有限公司", "divested", C, "睛航生物醫學股份有限公司-帳入透過其他綜合損益按公允價值衡量之金融資產"),
    ("M1321", "視航生物醫學股份有限公司", "share_buyer", C, "交易相對人：視航生物醫學股份有限公司"),
    ("M1339", "探網科技股份有限公司", "investee", C, "本公司董事會決議增加對探網科技股份有限公司之股權投資"),
    ("M1357", "富邦能源股份有限公司", "investee", C, "公告本公司參與富邦能源股份有限公司現金增資"),
    ("M1375", "Ecommerce Operations B.V.", "acquirer_of", C, "本公司擬以現金收購荷蘭商 Ecommerce Operations B.V. 100%股權"),
    ("M1393", "中保投資股份有限公司", "acquirer_of", P, "公告董事會決議現金收購中保投資股份有限公司POS機事業相關業務暨資產"),
    ("M1411", "Together Computer Inc.", "investee", C, "(1)交易相對人:Together Computer Inc.(2)與公司之關係:非關係人"),
    ("M1429", "Avenue Therapeutics, Inc.", "litigation_counterparty", C, "聲請人：Avenue Therapeutics, Inc.（下稱「Avenue」）"),
    ("M1429", "Avenue Therapeutics, Inc.", "contract_counterparty", U, "聲請人：Avenue Therapeutics, Inc.（下稱「Avenue」）"),
    ("M1447", "Skwentex International Company USA LLC", "investee", C, "本公司董事會決議取得Skwentex International Company USA LLC股權"),
    ("M1447", "翰可國際股份有限公司", "share_seller", C, "翰可國際股份有限公司與公司之關係：關係人"),
    ("M1465", "MPI Inc.", "investee", C, "代本公司日本子公司二十一世紀金融科技株式會社公告董事會決議認購 MPI Inc. 65%股權"),
    ("M1483", "藍新科技股份有限公司", "divested", C, "藍新科技股份有限公司普通股"),
    ("M1483", "福臨投資有限公司", "share_buyer", C, "交易相對人:福臨投資有限公司聯合報股份有限公司自然人共7位"),
    ("M1483", "聯合報股份有限公司", "share_buyer", C, "交易相對人:福臨投資有限公司聯合報股份有限公司自然人共7位"),
    ("M1501", "中美萬泰科技(股)公司", "investee", C, "代子公司瑞傳科技(股)公司公告取得中美萬泰科技(股)公司股權"),
    ("M1519", "上海吾貝貿易有限公司", "litigation_counterparty", U, "天津羅升與上海吾貝貿易有限公司買賣合同糾紛案件"),
    ("M1537", "宏易創新國際股份有限公司", "investee", C, "宏易創新國際股份有限公司私募普通股有價證券"),
    ("M1555", "中佳電力事業股份有限公司", "litigation_counterparty", U, "仲裁相對人:中佳電力事業股份有限公司"),
    ("M1591", "潤泰創新開發股份有限公司", "investee", C, "補充公告本公司購買潤泰創新開發股份有限公司股權事宜"),
    ("M1591", "三菱地所株式會社", "share_seller", C, "交易相對人：三菱地所株式會社"),
]


def main():
    recs = {}
    with open(IN, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                r = json.loads(line)
                recs[r["id"]] = r

    out, seen, dropped = [], set(), []
    for rid, target, rel, st, quote in ROWS:
        problems = []
        r = recs.get(rid)
        if r is None:
            problems.append("unknown id")
        else:
            hay_t, hay_x = r["title"], r["text"]
            if not (quote in hay_t or quote in hay_x):
                problems.append("quote not substring of title/text")
            if target not in quote:
                problems.append("target not in quote")
        if len(quote) > 200:
            problems.append("quote too long")
        if rel not in RELS:
            problems.append("bad relation")
        if st not in STATS:
            problems.append("bad status")
        key = (rid, target, rel)
        if key in seen:
            problems.append("duplicate")
        if problems:
            dropped.append((rid, target, rel, problems))
            continue
        seen.add(key)
        out.append({"id": rid, "target": target, "relation": rel, "status": st, "quote": quote})

    with open(OUT, "w", encoding="utf-8") as f:
        for o in out:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")

    with_rows = {o["id"] for o in out}
    zero = sorted(set(recs) - with_rows)
    print(f"input records: {len(recs)}")
    print(f"rows written: {len(out)}")
    print(f"records with zero rows: {len(zero)} -> {zero}")
    print(f"dropped rows: {len(dropped)}")
    for d in dropped:
        print("  DROP", d)


if __name__ == "__main__":
    main()
