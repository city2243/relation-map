import json, sys

IN = "/tmp/claude-0/s/701532693709/scratchpad/mi_in/g3.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi_out/g3.jsonl"

CD = "completed_or_decided"; PR = "proposed"; UN = "unknown"

# (id, target, relation, status, quote)
ROWS = [
 ("M0002", "NHOA S.A.", "investee", PR, "公開收購NHOA S.A.流通在外普通股11.13%"),
 ("M0020", "保勝投資股份有限公司", "litigation_counterparty", CD, "原告：保勝投資股份有限公司 被告：泰山企業股份有限公司"),
 ("M0038", "台塑中華先進化學股份有限公司", "investee", CD, "交易相對人：台塑中華先進化學股份有限公司；與公司之關係：無"),
 ("M0056", "台塑中華先進化學股份有限公司", "investee", CD, "台塑中華先進化學股份有限公司；與公司之關係：無"),
 ("M0074", "漢神購物中心股份有限公司", "divested", CD, "處分轉投資事業「漢神購物中心股份有限公司」部分股權"),
 ("M0074", "漢神投資股份有限公司", "share_buyer", CD, "漢神投資股份有限公司，其他關係人"),
 ("M0092", "大和投資有限公司", "acquired_by", PR, "公開收購人:大和投資有限公司"),
 ("M0110", "裕國冷凍冷藏股份有限公司", "acquirer_of", PR, "裕國冷凍冷藏股份有限公司(以下簡稱「裕國公司」或「被收購公司」)"),
 ("M0128", "長興光學材料(蘇州)有限公司", "divested", CD, "補充公告長興光學材料(蘇州)有限公司已完成股權交割"),
 ("M0128", "匯融科技產業園(蘇州)有限公司", "share_buyer", CD, "匯融科技產業園(蘇州)有限公司"),
 ("M0146", "江蘇華瀚醫藥科技有限公司", "investee", PR, "擬收購江蘇華瀚醫藥科技有限公司40%之股權"),
 ("M0146", "南京華訊智慧財產權顧問有限公司", "share_seller", PR, "交易相對人及其與公司之關係:南京華訊智慧財產權顧問有限公司；無"),
 ("M0164", "凱撒衛浴股份有限公司", "acquirer_of", PR, "公告本公司公開收購凱撒衛浴股份有限公司普通股"),
 ("M0182", "深圳市卓荦宇精密工具有限公司", "investee", CD, "(1)深圳市卓荦宇精密工具有限公司 51% 股權。"),
 ("M0182", "ZLY Precision Tool (Thailand) Co., Ltd.", "investee", CD, "(2)ZLY Precision Tool (Thailand) Co., Ltd. 51% 股權。"),
 ("M0200", "Neura Robotics GmbH", "investee", CD, "擬取得Neura Robotics GmbH增資新股案"),
 ("M0218", "山東華雲光電技術有限公司", "investee", CD, "公告取得山東華雲光電技術有限公司股權"),
 ("M0254", "Foxconn AI Solution (FR) SAS", "investee", CD, "公告本公司取得Foxconn AI Solution (FR) SAS股份"),
 ("M0272", "芝浦電子(Shibaura Electronics Co., Ltd)", "acquirer_of", PR, "被收購公司: 芝浦電子(Shibaura Electronics Co., Ltd)"),
 ("M0290", "Empower Semiconductor", "divested", CD, "Empower Semiconductor (\"Empower\") 之特別股"),
 ("M0290", "Analog Devices Inc.", "share_buyer", CD, "Analog Devices Inc. (\"ADI\")"),
 ("M0308", "諾貝兒寶貝股份有限公司", "acquirer_of", PR, "公告本公司公開收購諾貝兒寶貝股份有限公司普通股股份"),
 ("M0326", "英華達(西安)通信科技有限公司", "divested", CD, "代子公司Inventec Appliances (Cayman) Holding Corp.公告處分英華達(西安)通信科技有限公司100%股權"),
 ("M0326", "西安依山博學文化控股集團有限公司", "share_buyer", CD, "交易相對人:西安依山博學文化控股集團有限公司或其關聯方"),
 ("M0344", "華映科技(集團)股份有限公司", "litigation_counterparty", CD, "申請人:華映科技(集團)股份有限公司"),
 ("M0362", "神盾股份有限公司", "investee", CD, "董事會決議認購神盾股份有限公司私募普通股"),
 ("M0380", "致茂電子股份有限公司", "litigation_counterparty", UN, "被告：致茂電子股份有限公司"),
 ("M0398", "敦泰電子股份有限公司", "litigation_counterparty", UN, "被告：敦泰電子股份有限公司"),
 ("M0452", "Everport Terminal Services Inc.", "investee", CD, "Everport Terminal Services Inc. 5.57%股權"),
 ("M0452", "Clove Holding Ltd.", "share_seller", CD, "Clove Holding Ltd.(本公司之關係人)"),
 ("M0488", "三發地產股份有限公司", "acquirer_of", CD, "4.被收購有價證券之公開發行公司名稱:三發地產股份有限公司"),
 ("M0524", "日盛證券投資信託股份有限公司", "merger_party", CD, "與日盛證券投資信託股份有限公司（消滅公司，簡稱日盛投信）"),
 ("M0542", "飛漲私人股份有限公司", "investee", CD, "凱基人壽公告董事會決議投資飛漲私人股份有限公司"),
 ("M0560", "元大證券投資信託股份有限公司", "acquirer_of", PR, "元大證券投資信託股份有限公司（以下簡稱元大投信）"),
 ("M0578", "京城銀國際租賃股份有限公司", "divested", CD, "出售子公司京城銀國際租賃股份有限公司100%股權"),
 ("M0578", "天籟投資股份有限公司", "share_buyer", CD, "交易相對人：天籟投資股份有限公司、天剛投資股份有限公司、吉網投資股份有限公司、安網投資股份有限公司、泰網投資股份有限公司"),
 ("M0578", "天剛投資股份有限公司", "share_buyer", CD, "交易相對人：天籟投資股份有限公司、天剛投資股份有限公司、吉網投資股份有限公司、安網投資股份有限公司、泰網投資股份有限公司"),
 ("M0578", "吉網投資股份有限公司", "share_buyer", CD, "交易相對人：天籟投資股份有限公司、天剛投資股份有限公司、吉網投資股份有限公司、安網投資股份有限公司、泰網投資股份有限公司"),
 ("M0578", "安網投資股份有限公司", "share_buyer", CD, "交易相對人：天籟投資股份有限公司、天剛投資股份有限公司、吉網投資股份有限公司、安網投資股份有限公司、泰網投資股份有限公司"),
 ("M0578", "泰網投資股份有限公司", "share_buyer", CD, "交易相對人：天籟投資股份有限公司、天剛投資股份有限公司、吉網投資股份有限公司、安網投資股份有限公司、泰網投資股份有限公司"),
 ("M0596", "吉信股份有限公司", "investee", CD, "代子公司台灣人壽保險(股)公司公告決議參與吉信股份有限公司現金增資"),
 ("M0614", "軒郁國際股份有限公司", "investee", CD, "交易相對人：軒郁國際股份有限公司與公司之關係：非本公司關係人"),
 ("M0632", "WT Morrihan Investment Limited", "investee", PR, "新設立之子公司WT Morrihan Investment Limited"),
 ("M0632", "茂宣", "joint_venture_partner", PR, "重要子公司茂宣合資新設加拿大商"),
 ("M0650", "PACM CPT Media Limited", "investee", CD, "本公司董事會決議投資PACM CPT Media Limited"),
 ("M0668", "Siegfried Asset Management Limited", "share_buyer", CD, "(A)交易相對人：Siegfried Asset Management Limited"),
 ("M0686", "GenBody Inc.", "litigation_counterparty", CD, "被告: GenBody Inc."),
 ("M0704", "威剛（北京）汽車有限公司", "investee", CD, "公告投資威剛（北京）汽車有限公司普通股"),
 ("M0740", "頤盛投資股份有限公司", "acquired_by", PR, "頤盛投資股份有限公司（下稱頤盛投資）"),
 ("M0776", "中華碩銓科技股份有限公司", "litigation_counterparty", UN, "被告：中華碩銓科技股份有限公司"),
 ("M0794", "元德投資股份有限公司", "acquired_by", PR, "公開收購人元德投資股份有限公司、佳峻投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司皆為國內公司"),
 ("M0794", "佳峻投資股份有限公司", "acquired_by", PR, "公開收購人元德投資股份有限公司、佳峻投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司皆為國內公司"),
 ("M0794", "鳳凰酒店股份有限公司", "acquired_by", PR, "公開收購人元德投資股份有限公司、佳峻投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司皆為國內公司"),
 ("M0794", "元翔國際開發有限公司", "acquired_by", PR, "公開收購人元德投資股份有限公司、佳峻投資股份有限公司、鳳凰酒店股份有限公司、元翔國際開發有限公司皆為國內公司"),
 ("M0812", "零壹科技股份有限公司", "investee", CD, "零壹科技股份有限公司（下稱「零壹公司」）之私募普通股"),
 ("M0848", "東曜藥業股份有限公司", "divested", PR, "東曜藥業股份有限公司(香港上市代號 1875.HK)普通股"),
 ("M0848", "藥明合聯生物技術有限公司", "share_buyer", PR, "藥明合聯生物技術有限公司(股票代碼：2268.HK)"),
 ("M0866", "Pfizer Inc.", "litigation_counterparty", UN, "原告：Pfizer Inc. 被告：友霖生技醫藥股份有限公司"),
 ("M0884", "HGQ ASIA PTE. LTD.", "investee", PR, "交易相對人：HGQ ASIA PTE. LTD.與公司之關係：無"),
 ("M0920", "明基醫院集團股份有限公司", "investee", CD, "子公司合富(中國)醫療科技股份有限公司，擬投資明基醫院集團股份有限公司股權案"),
 ("M0938", "台鋼建設事業股份有限公司", "investee", CD, "公告取得台鋼建設事業股份有限公司(原鴻翊國際股份有限公司)私募普通股"),
 ("M0956", "Alpha and Omega Semiconductor Limited", "litigation_counterparty", CD, "Alpha and Omega Semiconductor Limited、Alpha and Omega Semiconductor Incorporated 及 Jireh Semiconductor Incorporated"),
 ("M0956", "Alpha and Omega Semiconductor Incorporated", "litigation_counterparty", CD, "Alpha and Omega Semiconductor Limited、Alpha and Omega Semiconductor Incorporated 及 Jireh Semiconductor Incorporated"),
 ("M0956", "Jireh Semiconductor Incorporated", "litigation_counterparty", CD, "Alpha and Omega Semiconductor Limited、Alpha and Omega Semiconductor Incorporated 及 Jireh Semiconductor Incorporated"),
 ("M0974", "無錫華陽科技有限公司", "investee", CD, "無錫華陽科技有限公司(以下簡稱「華陽科技」)"),
 ("M0992", "Jvv International Limited", "share_seller", CD, "Jvv International Limited 及Pool Villa Properties Limited公司"),
 ("M0992", "Pool Villa Properties Limited", "share_seller", CD, "Jvv International Limited 及Pool Villa Properties Limited公司"),
 ("M1028", "愷蘭電力(股)公司", "divested", CD, "代重要子公司愷森能源(股)公司公告擬處分愷蘭電力(股)公司股權案"),
 ("M1028", "愷捷能源(股)公司", "share_buyer", CD, "交易相對人：愷捷能源(股)公司關係：其他關係人"),
 ("M1046", "WESTERN UNION FINANCIAL SERVICES, INC.", "litigation_counterparty", UN, "被告:WESTERN UNION FINANCIAL SERVICES, INC.(以下簡稱「WU公司」)"),
 ("M1046", "SOUTH SEAS DATA LLC", "litigation_counterparty", UN, "SOUTH SEAS DATA LLC(以下簡稱「SSD公司」)"),
 ("M1082", "臺灣證券交易所(股)公司", "investee", CD, "臺灣證券交易所(股)公司普通股"),
 ("M1082", "道記實業股份有限公司", "share_seller", CD, "交易相對人：道記實業股份有限公司與公司關係：非關係人"),
 ("M1100", "成都啟臣微電子股份有限公司", "investee", CD, "代孫公司普誠科技(深圳)有限公司增加成都啟臣微電子股份有限公司股份之投資案"),
 ("M1136", "諧永投資股份有限公司", "divested", CD, "諧永投資股份有限公司普通股"),
 ("M1136", "迅捷投資股份有限公司", "share_buyer", CD, "交易相對人：迅捷投資股份有限公司其與公司之關係：無"),
 ("M1154", "鑫創科技股份有限公司", "divested", CD, "鑫創科技股份有限公司(下稱「鑫創」)私募普通股"),
 ("M1172", "博來科技股份有限公司", "acquirer_of", PR, "被收購有價證券之公開發行公司名稱:博來科技股份有限公司"),
 ("M1190", "臺灣生物醫藥製造股份有限公司", "investee", CD, "公告本公司董事會決議投資臺灣生物醫藥製造股份有限公司"),
 ("M1208", "Bristol Myers Squibb", "litigation_counterparty", UN, "原告- Bristol Myers Squibb（BMS)and Pfizer Inc.(Pfizer)"),
 ("M1208", "Pfizer Inc.", "litigation_counterparty", UN, "原告- Bristol Myers Squibb（BMS)and Pfizer Inc.(Pfizer)"),
 ("M1226", "先進光電科技股份有限公司", "litigation_counterparty", UN, "原告：先進光電科技股份有限公司被告：江蘇久禾光電有限公司"),
 ("M1262", "Millennium Biomedical, Inc.", "investee", PR, "本公司董事會決議透過100%子公司AST VisionCare Inc.取得Millennium Biomedical, Inc.股權"),
 ("M1280", "神雋股份有限公司", "divested", CD, "神雋股份有限公司普通股股權"),
 ("M1280", "神盾股份有限公司", "share_buyer", CD, "交易相對人：神盾股份有限公司與公司之關係：本公司關係人"),
 ("M1298", "聖展生技股份有限公司", "acquirer_of", PR, "讓與方：聖展生技股份有限公司（以下簡稱「聖展公司」）"),
 ("M1352", "巧克科技新媒體股份有限公司", "investee", CD, "交易相對人：巧克科技新媒體股份有限公司(2)與公司之關係：非本公司關係人"),
 ("M1370", "城鋒科技股份有限公司", "investee", CD, "交易相對人：城鋒科技股份有限公司及其股東與本公司之關係：無"),
 ("M1388", "眾意能源股份有限公司", "investee", CD, "(1)交易相對人：眾意能源股份有限公司(2)與公司之關係：無"),
 ("M1406", "Naddic Games Co., Ltd.", "investee", PR, "公告本公司董事會通過轉投資Naddic Games Co., Ltd.股權案"),
 ("M1424", "梭特科技股份有限公司", "investee", CD, "梭特科技股份有限公司；非關係人"),
 ("M1442", "標捷能源股份有限公司", "litigation_counterparty", CD, "原告:標捷能源股份有限公司(下稱標捷公司)"),
 ("M1460", "第一生化科技(股)公司", "investee", CD, "公告本公司董事會決議通過在新台幣4,140萬額度內參與第一生化科技(股)公司現金增資案"),
 ("M1478", "藍新科技股份有限公司", "divested", CD, "藍新科技股份有限公司普通股"),
 ("M1496", "全宇昕科技股份有限公司", "acquirer_of", CD, "4.被收購有價證券之公開發行公司名稱:全宇昕科技股份有限公司"),
 ("M1514", "簡訊王數位媒體有限公司", "investee", CD, "收購或受讓股份標的公司之名稱:簡訊王數位媒體有限公司"),
 ("M1514", "藍橙企業有限公司", "share_seller", CD, "魏正松、藍橙企業有限公司"),
 ("M1532", "富邦能源股份有限公司", "investee", CD, "交易相對人：富邦能源股份有限公司與公司之關係：其他關係人"),
 ("M1568", "紘成綠能科技股份有限公司", "investee", CD, "紘成綠能科技股份有限公司；非關係人"),
]

# Records reviewed and deliberately given zero rows (for the report):
# M0236 (intra-group reorganisation), M0416 (contractor / unnamed individual complainant),
# M0434, M0506, M1010, M1586 (government / bureau or contractor counterparties),
# M0470, M0722 (vessel / equipment sellers), M0758, M1118, M1334 (intra-group transfers),
# M0830, M1064 (limited-partnership interests), M0902, M1244, M1316 (unnamed new companies),
# M1550 (government body arbitration), M0668 (fund units; counterparty kept as share_buyer)

recs = {}
with open(IN, encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line:
            r = json.loads(line)
            recs[r["id"]] = r

ok, bad, seen = [], [], set()
for rid, target, rel, status, quote in ROWS:
    r = recs.get(rid)
    reason = None
    if r is None:
        reason = "no record"
    elif len(quote) > 200:
        reason = "quote too long"
    elif target not in quote:
        reason = "target not in quote"
    elif not (quote in (r.get("title") or "") or quote in (r.get("text") or "")):
        reason = "quote not substring of title/text"
    elif (rid, target, rel) in seen:
        reason = "duplicate"
    if reason:
        bad.append((rid, target, rel, reason))
        continue
    seen.add((rid, target, rel))
    ok.append({"id": rid, "target": target, "relation": rel, "status": status, "quote": quote})

with open(OUT, "w", encoding="utf-8") as f:
    for row in ok:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

with_rows = {row["id"] for row in ok}
zero = sorted(set(recs) - with_rows)
print("input records:", len(recs))
print("rows written:", len(ok))
print("dropped:", len(bad))
for b in bad:
    print("  DROP", b)
print("records with zero rows:", len(zero), zero)
