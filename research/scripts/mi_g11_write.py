import json, os, sys

BASE = "/tmp/claude-0/s/701532693709/scratchpad"
IN_PATH = os.path.join(BASE, "mi_in", "g11.jsonl")
OUT_PATH = os.path.join(BASE, "mi_out", "g11.jsonl")

CD = "completed_or_decided"
PR = "proposed"
TM = "terminated"
UK = "unknown"

# (id, target, relation, status, quote)  -- judgments made by reading each record
ROWS = [
    ("M0010", "Amy Food,Inc.", "investee", CD,
     "代子公司DaChan (USA),Inc.公告現金增資Amy Food,Inc."),
    ("M0028", "天龍投資有限公司", "investee", CD,
     "公告本公司增資天龍投資有限公司"),
    ("M0046", "神達控股股份有限公司", "investee", CD,
     "(補充115/11/4公告)本公司參與神達控股股份有限公司現金增資案"),
    ("M0064", "品嘉建設股份有限公司", "investee", CD,
     "(1)交易對象：品嘉建設股份有限公司"),
    ("M0082", "東元精電股份有限公司", "merger_party", CD,
     "本公司與東元精電股份有限公司(以下簡稱「東元精電」)於113年4月10日分別經各自董事會同意以本公司為存續公司進行合併"),
    ("M0100", "鑽全實業股份有限公司", "investee", CD,
     "本公司董事會決議認購鑽全實業股份有限公司私募普通股"),
    ("M0118", "Innovation West Mantewe Pte. Ltd.", "divested", CD,
     "Innovation West Mantewe Pte. Ltd.普通股2.事實發生日:113/3/29~113/3/29"),
    ("M0118", "CNGR Hong Kong Material Science & Technology Co., Limited", "share_buyer", CD,
     "交易相對人：CNGR Hong Kong Material Science & Technology Co., Limited與公司之關係：無"),
    ("M0136", "韓國協和麒麟公司", "contract_counterparty", TM,
     "本公司接獲新藥Nephoxil韓國授權夥伴韓國協和麒麟公司「Kyowa Kirin Korea Co., Ltd.」"),
    ("M0154", "鴻翊國際股份有限公司", "investee", CD,
     "公告決議認購鴻翊國際股份有限公司私募普通股"),
    ("M0172", "北海道日野自動車株式会社", "investee", CD,
     "公告本公司取得北海道日野自動車株式会社之股權"),
    ("M0172", "日野自動車株式会社", "share_seller", CD,
     "交易相對人：日野自動車株式会社與公司之關係：日野自動車株式会社為和泰財務報表之關係人"),
    ("M0190", "宇智網通股份有限公司", "acquirer_of", CD,
     "本公司董事會決議通過公開收購宇智網通股份有限公司普通股"),
    ("M0208", "開鴻能源股份有限公司", "investee", CD,
     "公告本公司參與投資開鴻能源股份有限公司"),
    ("M0226", "SAIGON STEC CO.,LTD.", "investee", CD,
     "代子公司FULLERTAIN INFORMATION TECHNOLOGIES LIMITED公告取得SAIGON STEC CO.,LTD.股權"),
    ("M0226", "Sharp Sensing Technology Corporation", "share_seller", CD,
     "(1)Sharp Sensing Technology Corporation；關聯公司"),
    ("M0226", "S-Takaya Electronics Industry Co., LTD", "share_seller", CD,
     "(2)S-Takaya Electronics Industry Co., LTD；無"),
    ("M0244", "India Chip Private Limited", "investee", CD,
     "India Chip Private Limited股權2.事實發生日:115/1/14~115/1/14"),
    ("M0262", "仲穎智能科技（蘇州）有限公司", "divested", CD,
     "代子公司仁寶電腦工業（中國）有限公司公告處分其所持有仲穎智能科技（蘇州）有限公司之31.7352%股權"),
    ("M0280", "芝浦電子(Shibaura Electronics Co., Ltd)", "acquirer_of", CD,
     "被收購公司: 芝浦電子(Shibaura Electronics Co., Ltd)"),
    ("M0298", "鴻翊國際股份有限公司", "investee", CD,
     "公告決議認購鴻翊國際股份有限公司私募普通股"),
    ("M0316", "富逸投資股份有限公司", "investee", CD,
     "富逸投資股份有限公司(以下稱「富逸」) 及Embedded City Limited(以下稱“ECL”)之普通股"),
    ("M0316", "Embedded City Limited", "investee", CD,
     "富逸投資股份有限公司(以下稱「富逸」) 及Embedded City Limited(以下稱“ECL”)之普通股"),
    ("M0316", "Argus Holdings Limited", "share_seller", CD,
     "富逸及ECL股東, 包括Esquarre Capital、Argus Holdings Limited、Mega Harvest International Limited及其他自然人股東"),
    ("M0316", "Mega Harvest International Limited", "share_seller", CD,
     "富逸及ECL股東, 包括Esquarre Capital、Argus Holdings Limited、Mega Harvest International Limited及其他自然人股東"),
    ("M0334", "Safion GmbH", "investee", CD,
     "公告本公司董事會決議投資子公司Chroma Europe Holding B.V. 以1,500萬歐元購買Safion GmbH 100% 股權"),
    ("M0334", "Dr. Ing. A. Gitis GmbH & Co. KG", "share_seller", CD,
     "(1).Dr. Ing. A. Gitis GmbH & Co. KG (2).Beckers Holding GmbH"),
    ("M0334", "Beckers Holding GmbH", "share_seller", CD,
     "(1).Dr. Ing. A. Gitis GmbH & Co. KG (2).Beckers Holding GmbH"),
    ("M0388", "神準科技股份有限公司", "investee", CD,
     "公告本公司董事會決議通過擬參與神準科技股份有限公司現金增資認購案"),
    ("M0406", "光耀科技股份有限公司", "divested", CD,
     "本公司董事會決議處分光耀科技股份有限公司股權案 (補充公告處份利益)"),
    ("M0406", "元德投資股份有限公司", "share_buyer", CD,
     "元德投資股份有限公司、佳俊投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司、陳O富"),
    ("M0406", "佳俊投資股份有限公司", "share_buyer", CD,
     "元德投資股份有限公司、佳俊投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司、陳O富"),
    ("M0406", "鳳凰酒店股份有限公司", "share_buyer", CD,
     "元德投資股份有限公司、佳俊投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司、陳O富"),
    ("M0406", "元翔國際開發有限公司", "share_buyer", CD,
     "元德投資股份有限公司、佳俊投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司、陳O富"),
    ("M0424", "松尾電機株式會社", "investee", CD,
     "本公司代子公司釜屋電機株式會社公告取得松尾電機株式會社私募普通股"),
    ("M0460", "嘉里國際物流股份有限公司", "investee", CD,
     "嘉里國際物流股份有限公司普通股股權2.事實發生日:115/7/15~115/7/15"),
    ("M0460", "台灣嘉里投資股份有限公司", "share_seller", CD,
     "台灣嘉里投資股份有限公司；本公司之關係人"),
    ("M0442", "臺中捷運股份有限公司", "litigation_counterparty", CD,
     "聲請人:臺中市政府臺中捷運股份有限公司相對人:本公司齊裕營造股份有限公司(下稱:齊裕公司)宇球國際興業有限公司嘉謜工程行"),
    ("M0442", "宇球國際興業有限公司", "litigation_counterparty", CD,
     "聲請人:臺中市政府臺中捷運股份有限公司相對人:本公司齊裕營造股份有限公司(下稱:齊裕公司)宇球國際興業有限公司嘉謜工程行"),
    ("M0478", "連江縣馬祖連江航業有限公司", "litigation_counterparty", CD,
     "1.法律事件之當事人:連江縣政府、連江縣馬祖連江航業有限公司、高鼎遊艇股份有限公司及新華航業股份有限公司"),
    ("M0496", "養心餐飲股份有限公司", "investee", CD,
     "公告本公司董事會決議通過投資養心餐飲股份有限公司股權"),
    ("M0514", "臺灣證券交易所股份有限公司", "divested", CD,
     "富邦金控代子公司富邦證券公告處分臺灣證券交易所股份有限公司普通股(補充112/10/26公告)"),
    ("M0514", "全國農業金庫股份有限公司", "share_buyer", CD,
     "(1)交易相對人：全國農業金庫股份有限公司"),
    ("M0532", "義和能源股份有限公司", "investee", CD,
     "富邦金控代富邦能源公告參與義和能源股份有限公司現金增資"),
    ("M0550", "三商美邦保險代理人股份有限公司", "investee", CD,
     "本公司擬取得三商美邦保險代理人股份有限公司之100%股權"),
    ("M0550", "三商投資控股股份有限公司", "share_seller", CD,
     "交易相對人：三商投資控股股份有限公司"),
    ("M0568", "鑽石高新投資股份有限公司", "investee", PR,
     "台新金控代子公司台新人壽公告擬參與鑽石高新投資股份有限公司現金增資"),
    ("M0586", "鴻勁精密股份有限公司", "investee", CD,
     "代子公司中國信託商業銀行公告擬以競價拍賣方式取得鴻勁精密股份有限公司首次公開發行之股票"),
    ("M0604", "玉山金融控股股份有限公司", "merger_party", CD,
     "普通股股票轉換玉山金融控股股份有限公司（下稱「玉山金控」）新股發行之普通股"),
    ("M0604", "三商美邦人壽保險股份有限公司", "divested", CD,
     "採用權益法之被投資公司三商美邦人壽保險股份有限公司（下稱「三商壽」）"),
    ("M0640", "UNIMICRON JAPAN CO.,LTD.", "divested", CD,
     "本公司代子公司UMTC HOLDINGS LIMITED公告擬處分UNIMICRON JAPAN CO.,LTD.全部股權之相關資料"),
    ("M0640", "MEIKO ELECTRONICS CO.,LTD.", "share_buyer", CD,
     "交易相對人：MEIKO ELECTRONICS CO.,LTD. 其與公司之關係：無"),
    ("M0658", "南方科技股份有限公司", "investee", CD,
     "本公司董事會決議擬投資南方科技股份有限公司(更正內容)"),
    ("M0676", "智研科技股份有限公司", "investee", CD,
     "本公司董事會決議收購智研科技股份有限公司100%股權案(會計師出具合理性意見誤植)"),
    ("M0694", "經緯航太科技股份有限公司", "investee", CD,
     "代子公司鼎創有限公司(簡稱鼎創)及理本投資有限公司(簡稱理本)公告取得經緯航太科技股份有限公司普通股"),
    ("M0730", "耀連科技股份有限公司", "investee", CD,
     "更正公告本公司董事會通過投資耀連科技股份有限公司案"),
    ("M0748", "巨頻科技股份有限公司", "investee", CD,
     "公告本公司董事會決議取得巨頻科技股份有限公司股權"),
    ("M0748", "信邦電子股份有限公司", "share_seller", CD,
     "信邦電子股份有限公司、 瑜美投資股份有限公司、王將投資有限公司、美商Delta Electronics Mfg. Corp.及自然人47人"),
    ("M0748", "瑜美投資股份有限公司", "share_seller", CD,
     "信邦電子股份有限公司、 瑜美投資股份有限公司、王將投資有限公司、美商Delta Electronics Mfg. Corp.及自然人47人"),
    ("M0748", "王將投資有限公司", "share_seller", CD,
     "信邦電子股份有限公司、 瑜美投資股份有限公司、王將投資有限公司、美商Delta Electronics Mfg. Corp.及自然人47人"),
    ("M0748", "美商Delta Electronics Mfg. Corp.", "share_seller", CD,
     "信邦電子股份有限公司、 瑜美投資股份有限公司、王將投資有限公司、美商Delta Electronics Mfg. Corp.及自然人47人"),
    ("M0766", "新群科技股份有限公司", "investee", CD,
     "新群科技股份有限公司 普通股2.事實發生日:115/05/18"),
    ("M0784", "翊光", "investee", CD,
     "翊光普通股2.事實發生日:115/8/6~115/8/6"),
    ("M0784", "翊光電子(股)公司", "share_seller", CD,
     "翊光電子(股)公司,非關係人"),
    ("M0820", "Infineon Technologies Power Semitech Co., Ltd.", "investee", CD,
     "代子公司ASE (Korea) Inc.公告預計取得Infineon Technologies Power Semitech Co., Ltd.100%普通股股權"),
    ("M0820", "Infineon Technologies AG", "share_seller", CD,
     "交易相對人：Infineon Technologies AG與公司之關係：無"),
    ("M0838", "龍杏生技製藥股份有限公司", "investee", PR,
     "代重要子公司台灣味群工業股份有限公司公告收購龍杏生技製藥股份有限公司之股權—修改說明"),
    ("M0856", "易威生醫科技股份有限公司", "acquired_by", CD,
     "本公司董事會決議與易威生醫科技股份有限公司進行股份轉換案暨本公司普通股終止上櫃案。"),
    ("M0874", "星雲電腦公司", "acquirer_of", CD,
     "公告董事會決議公開收購星雲電腦公司普通股股份"),
    ("M0892", "永進機械工業股份有限公司", "investee", CD,
     "董事會決議通過取得永進機械工業股份有限公司10%股權"),
    ("M0892", "SMS Group GmbH", "share_seller", CD,
     "SMS Group GmbH 非公司之關係人"),
    ("M0910", "台灣鉅邁股份有限公司", "acquirer_of", CD,
     "本公司董事會決議通過公開收購台灣鉅邁股份有限公司普通股股份"),
    ("M0928", "奇鼎科技股份有限公司", "investee", CD,
     "奇鼎科技股份有限公司私募普通股2.事實發生日:115/03/09"),
    ("M0946", "Starman Gemtek LLC", "investee", CD,
     "(補充公告)代子公司G-Technology Investment Co., Ltd.公告初期投資 Starman Gemtek LLC 股權案"),
    ("M0946", "Starman New Photonics", "joint_venture_partner", CD,
     "G-Technology Investment Co., Ltd.與Starman New Photonics合資設立Starman Gemtek LLC"),
    ("M0964", "系統電子工業股份有限公司", "investee", CD,
     "公告本公司取得系統電子工業股份有限公司私募普通股"),
    ("M0982", "牧東光電股份有限公司", "investee", CD,
     "公告本公司董事會決議認購牧東光電股份有限公司私募普通股"),
    ("M1000", "芯鼎科技股份有限公司", "investee", CD,
     "公告本公司取得芯鼎科技股份有限公司私募普通股"),
    ("M1018", "天良生物科技企業股份有限公司", "acquirer_of", PR,
     "公告世紀民生科技股份有限公司和星雲電腦股份有限公司擬聯合公開收購天良生物科技企業股份有限公司之普通股股份(更正10.、11.、14.、20.及23.)"),
    ("M1018", "星雲電腦股份有限公司", "joint_venture_partner", PR,
     "公告世紀民生科技股份有限公司和星雲電腦股份有限公司擬聯合公開收購天良生物科技企業股份有限公司之普通股股份(更正10.、11.、14.、20.及23.)"),
    ("M1036", "翔耀實業股份有限公司", "investee", CD,
     "補行公告本公司取得翔耀實業股份有限公司私募普通股"),
    ("M1054", "遠雄巨蛋事業股份有限公司", "investee", CD,
     "本公司擬參與遠雄巨蛋事業股份有限公司現金增資計畫"),
    ("M1108", "華泰電子股份有限公司", "divested", CD,
     "本公司公告處分華泰電子股份有限公司私募特別股"),
    ("M1126", "全球數位媒體股份有限公司", "litigation_counterparty", CD,
     "本公司與全球數位媒體股份有限公司(以下簡稱全球數位公司)就106-109年11月間頻道授權費用爭議"),
    ("M1144", "兆軒建設股份有限公司", "investee", CD,
     "本公司董事會決議擬投資兆軒建設股份有限公司"),
    ("M1162", "金仁寶總部資產開發股份有限公司", "investee", CD,
     "董事會通過現金增資金仁寶總部資產開發股份有限公司"),
    ("M1180", "Network Box Holdings Limited", "investee", CD,
     "補充公告本公司董事會決議通過以現金取得 Network Box Holdings Limited 70%之普通股股權"),
    ("M1198", "矽統科技股份有限公司", "acquired_by", CD,
     "收購公司：矽統科技股份有限公司 (以下簡稱矽統公司)"),
    ("M1216", "泰福生技股份有限公司", "investee", CD,
     "公告本公司董事會決議通過擬參與對泰福生技股份有限公司現金增資案(補充說明114年5月23日公告)"),
    ("M1234", "台塑新智能科技股份有限公司", "investee", CD,
     "公告本公司增加投資台塑新智能科技股份有限公司"),
    ("M1252", "Primevera Therapeutics, LLC", "contract_counterparty", CD,
     "Primevera Therapeutics, LLC ; 本公司關係人"),
    ("M1270", "Kawakita Farm Co., Ltd.", "investee", CD,
     "代本公司之子公司斯其大日本株式會社公告擬投資Kawakita Farm Co., Ltd.之股權"),
    ("M1288", "遠東生物科技股份有限公司", "investee", CD,
     "公告董事會決議認購遠東生物科技股份有限公司私募普通股"),
    ("M1306", "承傑有限公司", "litigation_counterparty", UK,
     "上訴人：承傑有限公司(下稱承傑公司)被上訴人：本公司"),
    ("M1324", "Carl Zeiss Vision International GmbH", "acquired_by", CD,
     "買方：Carl Zeiss Vision International GmbH (以下簡稱「德國卡爾蔡司」)"),
    ("M1342", "Eyenovia, Inc.", "contract_counterparty", TM,
     "契約或承諾相對人:Eyenovia, Inc."),
    ("M1342", "Harrow Inc.", "contract_counterparty", CD,
     "決定與具深厚市場經驗及具備突出銷售能力的Harrow Inc.合作進行APP13007於美國市場的商業化"),
    ("M1378", "全通企業股份有限公司", "acquirer_of", PR,
     "代重要子公司加璽企業股份有限公司公告收購全通企業股份有限公司之全部營業案"),
    ("M1396", "敦品創新柒號工學電資股份有限公司", "investee", CD,
     "公告本公司投資敦品創新柒號工學電資股份有限公司"),
    ("M1414", "曜緯投資股份有限公司", "litigation_counterparty", CD,
     "本公司為原告，被告為曜緯投資股份有限公司及代表人朱家緯"),
    ("M1432", "禮曼生物科技股份有限公司", "investee", CD,
     "禮曼生物科技股份有限公司普通股2.事實發生日:114/3/26~114/3/26"),
    ("M1432", "恩斯特生物科技股份有限公司", "share_seller", CD,
     "恩斯特生物科技股份有限公司(非本公司關係人)"),
    ("M1450", "佳能國際股份有限公司", "acquirer_of", CD,
     "4.交易相對人(如合併另一方公司、分割讓與他公司、收購或受讓股份之交易對象):佳能國際股份有限公司"),
    ("M1450", "佳能國際股份有限公司", "share_buyer", CD,
     "4.交易相對人(如合併另一方公司、分割讓與他公司、收購或受讓股份之交易對象):佳能國際股份有限公司"),
    ("M1468", "天良公司", "acquirer_of", CD,
     "公告董事會決議公開收購天良公司普通股股份"),
    ("M1486", "福華智能股份有限公司", "divested", CD,
     "公告本公司董事會決議通過處分子公司福華智能股份有限公司全數股權案"),
    ("M1486", "亞洲資產股份有限公司", "share_buyer", CD,
     "交易相對人：亞洲資產股份有限公司與公司之關係：非關係人"),
    ("M1504", "Nextronics Engineering (Thailand) Co., Ltd.", "investee", CD,
     "Nextronics Engineering (Thailand) Co., Ltd.股權2.事實發生日:114/5/7~114/5/7"),
    ("M1522", "JIA HUA COMPANY LIMITED", "investee", CD,
     "本公司收購JIA HUA COMPANY LIMITED及JIA HUA TIEN GIANG COMPANY LIMITED 各51%股權"),
    ("M1522", "JIA HUA TIEN GIANG COMPANY LIMITED", "investee", CD,
     "本公司收購JIA HUA COMPANY LIMITED及JIA HUA TIEN GIANG COMPANY LIMITED 各51%股權"),
    ("M1540", "榮福股份有限公司", "divested", CD,
     "榮福股份有限公司 普通股2.事實發生日:114/08/12"),
    ("M1540", "金智富資產管理股份有限公司", "share_buyer", CD,
     "金智富資產管理股份有限公司；非關係人。"),
    ("M1558", "北基國際開發實業(股)公司", "investee", CD,
     "本公司董事會通過取得北基國際開發實業(股)公司股權"),
    ("M1558", "泰嘉開發建設股份有限公司", "share_seller", CD,
     "關係人:泰嘉開發建設股份有限公司"),
    ("M1594", "全心投資控股股份有限公司", "acquired_by", CD,
     "本公司對全心投資控股股份有限公司公開收購本公司普通股股份之相關事宜說明"),
]

# Records that yield zero rows, with reason (for the report):
# M0352 (PE partnership, fund), M0370 (100% sub capital increase), M0622 (filer not a party),
# M0712 (government-owned urban renewal center), M0802 (new 100% sub), M1072 (masked plaintiff names),
# M1090 (new sub, no counterparty), M1360 (internal reorganisation), M1576 (leases),
# M0262 buyer is a partnership fund (only divested row kept) -- see ROWS for kept rows.


def main():
    recs = {}
    order = []
    with open(IN_PATH, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            recs[r["id"]] = r
            order.append(r["id"])

    valid, failures, seen = [], [], set()
    for (rid, target, rel, status, quote) in ROWS:
        r = recs.get(rid)
        if r is None:
            failures.append((rid, target, "id not in input"))
            continue
        hay_title, hay_text = r["title"], r["text"]
        problems = []
        if not (quote in hay_title or quote in hay_text):
            problems.append("quote not substring of title/text")
        if target not in quote:
            problems.append("target not in quote")
        if len(quote) > 200:
            problems.append("quote > 200 chars")
        key = (rid, target, rel)
        if key in seen:
            problems.append("duplicate")
        if problems:
            failures.append((rid, target, "; ".join(problems)))
            continue
        seen.add(key)
        valid.append({"id": rid, "target": target, "relation": rel,
                      "status": status, "quote": quote})

    if failures:
        print("FAILURES:")
        for f_ in failures:
            print("  ", f_)
        sys.exit(1)

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    rank = {rid: i for i, rid in enumerate(order)}
    valid.sort(key=lambda x: rank[x["id"]])
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        for row in valid:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    with_rows = {row["id"] for row in valid}
    zero = [rid for rid in order if rid not in with_rows]
    print("input records:", len(order))
    print("rows written:", len(valid))
    print("records with rows:", len(with_rows))
    print("records with zero rows:", len(zero))
    print("zero-row ids:", " ".join(zero))


if __name__ == "__main__":
    main()
