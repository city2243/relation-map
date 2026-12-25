import json, sys

IN = "/tmp/claude-0/s/701532693709/scratchpad/mi_in/g10.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi_out/g10.jsonl"

C = "completed_or_decided"
P = "proposed"
U = "unknown"

# (id, target, relation, status, quote)
ROWS = [
    ("M0009", "美國Teksacn Holdco, Inc.", "investee", C, "美國Teksacn Holdco, Inc. 全數已發行之股份"),
    ("M0009", "Teckscan Holdings, LLC", "share_seller", C, "非關係人。Teckscan Holdings, LLC。"),
    ("M0027", "台灣德亞瑪股份有限公司", "investee", C, "公告本公司取得台灣德亞瑪股份有限公司股權"),
    ("M0027", "日本德山株式會社", "share_seller", C, "交易相對人:日本德山株式會社"),
    ("M0045", "神達控股股份有限公司", "investee", C, "公告本公司董事會決議參與神達控股股份有限公司現金增資案"),
    ("M0063", "新昕資本股份有限公司", "investee", P, "公告本公司擬籌設新昕資本股份有限公司"),
    ("M0081", "薩摩亞環藝實業股份有限公司", "investee", C, "薩摩亞環藝實業股份有限公司普通股股權"),
    ("M0099", "鑽全實業股份有限公司", "investee", C, "本公司董事會決議認購鑽全實業股份有限公司私募普通股"),
    ("M0117", "Mannesmann Stainless Tubes GmbH", "investee", C, "代義大利子公司Cogne Acciai Speciali S.p.A.公告取得德國Mannesmann Stainless Tubes GmbH 100%股權"),
    ("M0117", "Salzgitter Mannesmann GmbH", "share_seller", C, "交易相對人：Salzgitter Mannesmann GmbH 及 Salzgitter Klockner-Werke GmbH"),
    ("M0117", "Salzgitter Klockner-Werke GmbH", "share_seller", C, "交易相對人：Salzgitter Mannesmann GmbH 及 Salzgitter Klockner-Werke GmbH"),
    ("M0135", "臺鹽綠能股份有限公司", "acquirer_of", C, "臺鹽綠能股份有限公司為本公司持股66.75%之子公司"),
    ("M0189", "Cosel Co., Ltd.", "investee", C, "公告本公司取得Cosel Co., Ltd. 普通股股票"),
    ("M0225", "ZF Foxconn Chassis Modules GmbH", "investee", C, "(1)ZF Foxconn Chassis Modules GmbH (更名前為ZF Chassis Modules GmbH)之普通股"),
    ("M0225", "ZF Friedrichshafen AG", "share_seller", C, "(1)普通股：ZF Friedrichshafen AG；無"),
    ("M0243", "河南鴻創科技有限公司", "investee", C, "代子公司鴻富錦精密電子(鄭州)有限公司公告取得河南鴻創科技有限公司股權"),
    ("M0261", "Semtech Corporation", "acquirer_of", P, "收購 Semtech Corporation 旗下 IoT 蜂巢式通訊模組事業"),
    ("M0279", "芝浦電子(Shibaura Electronics Co., Ltd)", "acquirer_of", P, "被收購公司: 芝浦電子(Shibaura Electronics Co., Ltd)"),
    ("M0297", "精英電腦(蘇州工業園區)有限公司", "divested", C, "代子公司Unitop 公告處分其轉投資公司精英電腦(蘇州工業園區)有限公司股權"),
    ("M0297", "江蘇吳中高科創業投資有限公司", "share_buyer", C, "交易相對人：江蘇吳中高科創業投資有限公司與公司之關係：無"),
    ("M0315", "兆基管理顧問股份有限公司", "investee", C, "本公司董事會通過投資兆基管理顧問股份有限公司特別股"),
    ("M0333", "Chroma Systems Solutions, Inc.", "investee", C, "公告本公司董事會通過取得子公司Chroma Systems Solutions, Inc.股權事宜"),
    ("M0351", "Saga-China Management Co., Ltd.", "divested", C, "Saga-China Management Co., Ltd. (A種特別股)"),
    ("M0387", "ON Semiconductor SSMP Philippines Corporation", "acquirer_of", P, "公告本公司擬以自有資金收購ON Semiconductor SSMP Philippines Corporation全部已發行股份"),
    ("M0387", "ON Semiconductor Japan Holdings Ltd.", "share_seller", P, "ON Semiconductor Japan Holdings Ltd."),
    ("M0405", "光耀科技股份有限公司", "divested", C, "公告本公司董事會決議處分光耀科技股份有限公司股權案"),
    ("M0405", "元德投資股份有限公司", "share_buyer", C, "元德投資股份有限公司、佳俊投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司"),
    ("M0405", "佳俊投資股份有限公司", "share_buyer", C, "元德投資股份有限公司、佳俊投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司"),
    ("M0405", "鳳凰酒店股份有限公司", "share_buyer", C, "元德投資股份有限公司、佳俊投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司"),
    ("M0405", "元翔國際開發有限公司", "share_buyer", C, "元德投資股份有限公司、佳俊投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司"),
    ("M0423", "台灣晶技(股)公司", "investee", C, "公告董事會決議參與認購台灣晶技(股)公司以私募方式辦理現金增資發行之普通股"),
    ("M0441", "郡都建設(股)公司", "investee", C, "交易相對人郡都建設(股)公司及其與公司之關係：無"),
    ("M0459", "嘉里國際物流股份有限公司", "investee", C, "嘉里國際物流股份有限公司普通股股權"),
    ("M0459", "台灣嘉里投資股份有限公司", "share_seller", C, "台灣嘉里投資股份有限公司；本公司之關係人"),
    ("M0495", "詮立廣告股份有限公司", "investee", C, "公告本公司董事會決議投資詮立廣告股份有限公司"),
    ("M0513", "第一金證券投資信託股份有限公司", "merger_party", C, "由華南永昌證券投資信託股份有限公司與第一金證券投資信託股份有限公司、兆豐國際證券投資信託股份有限公司及合作金庫證券投資信託股份有限公司進行 吸收合併"),
    ("M0513", "兆豐國際證券投資信託股份有限公司", "merger_party", C, "由華南永昌證券投資信託股份有限公司與第一金證券投資信託股份有限公司、兆豐國際證券投資信託股份有限公司及合作金庫證券投資信託股份有限公司進行 吸收合併"),
    ("M0513", "合作金庫證券投資信託股份有限公司", "merger_party", C, "由華南永昌證券投資信託股份有限公司與第一金證券投資信託股份有限公司、兆豐國際證券投資信託股份有限公司及合作金庫證券投資信託股份有限公司進行 吸收合併"),
    ("M0531", "Anthropic, PBC", "investee", C, "富邦金控代富邦人壽公告擬參與Anthropic, PBC之普通股初次公開發行"),
    ("M0549", "三商美邦人壽保險股份有限公司", "acquirer_of", C, "玉山金控公告董事會決議以股份轉換方式取得三商美邦人壽保險股份有限公司100%股權"),
    ("M0567", "鑽石一號投資股份有限公司", "investee", C, "台新金控代子公司台新人壽公告擬參與鑽石一號投資股份有限公司現金增資"),
    ("M0585", "吉信股份有限公司", "investee", C, "代台灣人壽保險(股)公司公告決議參與設立吉信股份有限公司"),
    ("M0603", "三商美邦人壽保險(股)公司", "divested", C, "以子公司三商美邦人壽保險(股)公司普通股股票轉換玉山金融控股(股)公司新股發行之普通股"),
    ("M0603", "玉山金融控股股份有限公司", "merger_party", C, "交易相對人：玉山金融控股股份有限公司與公司之關係：非關係人"),
    ("M0621", "宏昇營造股份有限公司", "litigation_counterparty", C, "公告本公司與宏昇營造股份有限公司於中華民國仲裁協會作成-和解契約"),
    ("M0639", "UNIMICRON JAPAN CO.,LTD.", "divested", C, "本公司公告擬處分UNIMICRON JAPAN CO.,LTD.全部股權之相關資料"),
    ("M0639", "MEIKO ELECTRONICS CO.,LTD.", "share_buyer", C, "交易相對人：MEIKO ELECTRONICS CO.,LTD.其與公司之關係：無"),
    ("M0657", "和碩聯合科技股份有限公司", "litigation_counterparty", C, "聲請人：和碩聯合科技股份有限公司(下稱和碩公司)"),
    ("M0675", "智研科技股份有限公司", "investee", C, "本公司董事會決議收購智研科技股份有限公司100%股權案"),
    ("M0693", "Magna AI, Inc.", "investee", C, "代子公司緯創數技投資控股(股)公司公告取得Magna AI, Inc.之股權"),
    ("M0711", "撼訊科技股份有限公司", "investee", C, "撼訊科技股份有限公司，私募普通股"),
    ("M0729", "耀連科技股份有限公司", "investee", C, "公告本公司董事會通過投資耀連科技股份有限公司案"),
    ("M0747", "長耀資產有限公司", "acquired_by", P, "本公司對長耀資產有限公司及華允資產管理股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M0747", "華允資產管理股份有限公司", "acquired_by", P, "本公司對長耀資產有限公司及華允資產管理股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M0765", "亞亞科技股份有限公司", "investee", C, "公告本公司董事會決議取得亞亞科技股份有限公司普通股股票"),
    ("M0783", "新源興開發有限公司", "litigation_counterparty", C, "被告：新源興開發有限公司(以下簡稱新源興公司)"),
    ("M0801", "家崎科技股份有限公司", "divested", C, "本公司擬處分家崎科技股份有限公司股權案。"),
    ("M0801", "技鋼科技股份有限公司", "share_buyer", C, "交易相對人：技鋼科技股份有限公司。"),
    ("M0819", "香港聯晟控股有限公司", "investee", C, "公告預計取得香港聯晟控股有限公司約16.48%之股權"),
    ("M0837", "龍杏生技製藥股份有限公司", "acquirer_of", C, "代重要子公司台灣味群工業股份有限公司公告收購龍杏生技製藥股份有限公司之股權"),
    ("M0855", "健喬信元醫藥生技股份有限公司", "acquired_by", P, "本公司接獲健喬信元醫藥生技股份有限公司申報及公告之公開收購申報書"),
    ("M0873", "普大應用材料股份有限公司", "acquirer_of", C, "公告本公司董事會決議收購普大應用材料股份有限公司股權"),
    ("M0909", "Alfenax Biologics Corp.", "investee", C, "公告本公司董事會決議通過投資Alfenax Biologics Corp."),
    ("M0909", "Alfresa Holdings Corp.", "joint_venture_partner", C, "與Alfresa Holdings Corp.、Kidswell Bio Corp.及Chiome Bioscience Inc.簽署「股東合資協議書」"),
    ("M0909", "Kidswell Bio Corp.", "joint_venture_partner", C, "與Alfresa Holdings Corp.、Kidswell Bio Corp.及Chiome Bioscience Inc.簽署「股東合資協議書」"),
    ("M0909", "Chiome Bioscience Inc.", "joint_venture_partner", C, "與Alfresa Holdings Corp.、Kidswell Bio Corp.及Chiome Bioscience Inc.簽署「股東合資協議書」"),
    ("M0927", "歐普仕化學科技股份有限公司", "divested", C, "歐普仕化學科技股份有限公司普通股"),
    ("M0927", "誠美材料科技股份有限公司", "share_buyer", C, "交易相對人：誠美材料科技股份有限公司"),
    ("M0945", "Starman Gemtek LLC", "investee", C, "公告初期投資 Starman Gemtek LLC 股權案"),
    ("M0963", "世碩投資(江蘇)有限公司", "divested", C, "代Aslink Precision Co., Ltd.公告處分世碩投資(江蘇)有限公司股權"),
    ("M0963", "CORNUCOPIA INVESTMENT ADVISORY AND MANAGEMENT PARTNERS INC", "share_buyer", C, "交易相對人: CORNUCOPIA INVESTMENT ADVISORY AND MANAGEMENT PARTNERS INC"),
    ("M0981", "誠拓興業股份有限公司", "acquired_by", P, "本公司對誠拓興業股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M0999", "文曄科技股份有限公司", "divested", C, "文曄科技股份有限公司公司甲種特別股(3036A)"),
    ("M1017", "天良生物科技企業股份有限公司", "acquirer_of", P, "世紀民生科技股份有限公司和星雲電腦股份有限公司擬聯合公開收購天良生物科技企業股份有限公司之普通股股份"),
    ("M1017", "星雲電腦股份有限公司", "joint_venture_partner", P, "世紀民生科技股份有限公司和星雲電腦股份有限公司擬聯合公開收購天良生物科技企業股份有限公司之普通股股份"),
    ("M1035", "eJoule International Limited", "litigation_counterparty", C, "公告本公司董事會決議就eJoule International Limited可轉債債權追償提起訴訟或聲請仲裁"),
    ("M1053", "遠雄巨蛋事業股份有限公司", "investee", C, "公告本公司擬參與遠雄巨蛋事業股份有限公司現金增資計畫"),
    ("M1071", "Vegesentials Limited", "litigation_counterparty", C, "(1)原告：Vegesentials Limited及Fibre Water Limited(2)被告：上海商業儲蓄銀行股份有限公司"),
    ("M1071", "Fibre Water Limited", "litigation_counterparty", C, "(1)原告：Vegesentials Limited及Fibre Water Limited(2)被告：上海商業儲蓄銀行股份有限公司"),
    ("M1089", "開鴻能源(股)公司", "investee", C, "代子公司瞳彩投資(股)公司公告擬參與合資設立開鴻能源(股)公司"),
    ("M1107", "Power Portal Sdn. Bhd.", "investee", C, "公告取得Power Portal Sdn. Bhd.100%股權"),
    ("M1125", "全球數位媒體股份有限公司", "litigation_counterparty", U, "代子公司新高雄有線電視(股)公司公告全球數位媒體股份有限公司追加114年頻道授權費用訴訟一事"),
    ("M1143", "玥軒開發建設股份有限公司", "investee", C, "公告本公司董事會決議擬投資玥軒開發建設股份有限公司"),
    ("M1161", "匯旭電力股份有限公司", "divested", C, "子公司匯旭電力股份有限公司100%股權"),
    ("M1161", "富邦能源股份有限公司", "share_buyer", C, "富邦能源股份有限公司"),
    ("M1179", "Network Box Holdings Limited", "investee", C, "公告本公司董事會決議通過擬以現金取得 Network Box Holdings Limited 70%之普通股股權"),
    ("M1197", "矽統科技股份有限公司", "acquired_by", C, "收購公司：矽統科技股份有限公司 (以下簡稱矽統公司)"),
    ("M1215", "泰福生技股份有限公司", "investee", C, "公告本公司董事會決議通過擬參與對泰福生技股份有限公司現金增資案"),
    ("M1233", "台塑中華先進化學股份有限公司", "investee", C, "公告本公司擬參與投資成立台塑中華先進化學股份有限公司"),
    ("M1251", "Jabbly Pharmaceuticals, LLC", "contract_counterparty", C, "之前重訊所述Jabbly Pharmaceuticals, LLC係該NewCo之暫定名稱"),
    ("M1269", "志聖工業股份有限公司", "joint_venture_partner", C, "本公司董事會決議通過本公司與志聖工業股份有限公司及Symphony（SYM）共同投資設立馬來西亞合資公司案"),
    ("M1269", "Symphony（SYM）", "joint_venture_partner", C, "本公司董事會決議通過本公司與志聖工業股份有限公司及Symphony（SYM）共同投資設立馬來西亞合資公司案"),
    ("M1305", "昆山意瑞特環保技術有限公司", "litigation_counterparty", U, "被告：昆山意瑞特環保技術有限公司、江西聯茂電子科技有限公司"),
    ("M1305", "江西聯茂電子科技有限公司", "litigation_counterparty", U, "被告：昆山意瑞特環保技術有限公司、江西聯茂電子科技有限公司"),
    ("M1323", "Carl Zeiss Vision International GmbH", "acquired_by", C, "買方：Carl Zeiss Vision International GmbH (以下簡稱「德國卡爾蔡司」)"),
    ("M1341", "光焱科技股份有限公司", "litigation_counterparty", U, "本公司對光焱科技股份有限公司，向智慧財產及商業法院提起專利侵權訴訟"),
    ("M1359", "Helios 1 Godo Kaisha", "investee", C, "日本公司Helios 1 Godo Kaisha 30%股權"),
    ("M1359", "Brawn Cade Pte., Ltd.", "share_seller", C, "Brawn Cade Pte., Ltd.；非關係人"),
    ("M1377", "復盛應用科技股份有限公司", "acquired_by", P, "本公司對復盛應用科技股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1395", "智電系統股份有限公司", "acquirer_of", P, "標的公司:智電系統股份有限公司(下稱「智電系統」)"),
    ("M1413", "濾能股份有限公司", "investee", C, "公告本公司取得濾能股份有限公司私募普通股"),
    ("M1431", "Avenue Therapeutics, Inc.", "contract_counterparty", C, "本公司董事會決議擬與Avenue Therapeutics, Inc.簽署「授權終止與計畫轉移協議」"),
    ("M1449", "佳能國際股份有限公司", "divested", C, "佳能國際股份有限公司普通股"),
    ("M1449", "佳能企業股份有限公司", "share_buyer", C, "交易相對人：佳能企業股份有限公司與公司之關係：其他關係人"),
    ("M1467", "信立化學股份有限公司", "acquired_by", P, "本公司對信立化學股份有限公司和世紀民生科技股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1467", "世紀民生科技股份有限公司", "acquired_by", P, "本公司對信立化學股份有限公司和世紀民生科技股份有限公司公開收購本公司普通股股份之相關事宜說明"),
    ("M1485", "宏康控股股份有限公司", "investee", C, "宏康控股股份有限公司普通股股權"),
    ("M1485", "廷茂有限公司", "share_seller", C, "廷茂有限公司：非關係人"),
    ("M1485", "艾德恩資產管理股份有限公司", "share_seller", C, "艾德恩資產管理股份有限公司：非關係人"),
    ("M1521", "江陰市澳星電氣有限公司", "litigation_counterparty", C, "原告：江陰市澳星電氣有限公司"),
    ("M1539", "榮福(股)公司", "investee", C, "公告董事會決議參與認購榮福(股)公司以私募方式辦理現金增資發行之普通股"),
    ("M1557", "星元電力股份有限公司", "investee", C, "本公司董事會決議收購荷蘭商東京電力國際公司所持有星元電力股份有限公司之全數股份"),
    ("M1557", "荷蘭商東京電力國際公司", "share_seller", C, "荷蘭商東京電力國際公司(下稱東電國際)"),
    ("M1593", "全心投資控股股份有限公司", "acquired_by", P, "公開收購人:全心投資控股股份有限公司"),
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
    for (rid, target, rel, status, quote) in ROWS:
        r = recs.get(rid)
        if r is None:
            dropped.append((rid, target, "no record"))
            continue
        src = r["title"] + "\n" + r["text"]
        if target not in quote:
            dropped.append((rid, target, "target not in quote"))
            continue
        if len(quote) > 200:
            dropped.append((rid, target, "quote too long"))
            continue
        if quote not in r["title"] and quote not in r["text"]:
            dropped.append((rid, target, "quote not substring of title/text"))
            continue
        key = (rid, target, rel)
        if key in seen:
            dropped.append((rid, target, "duplicate"))
            continue
        seen.add(key)
        out.append({"id": rid, "target": target, "relation": rel, "status": status, "quote": quote})

    with open(OUT, "w", encoding="utf-8") as f:
        for o in out:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")

    with_rows = {o["id"] for o in out}
    zero = sorted(k for k in recs if k not in with_rows)
    print("input records:", len(recs))
    print("rows written:", len(out))
    print("records with zero rows:", len(zero), zero)
    print("dropped:", len(dropped))
    for d in dropped:
        print("  DROP", d)


if __name__ == "__main__":
    main()
