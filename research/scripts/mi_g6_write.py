import json, sys
IN = "/tmp/claude-0/s/701532693709/scratchpad/mi_in/g6.jsonl"
OUT = "/tmp/claude-0/s/701532693709/scratchpad/mi_out/g6.jsonl"

# (id, target, relation, status, quote)
R = [
("M0005","嘉新琉球開發合同會社","investee","proposed","現金增資取得嘉新琉球開發合同會社股權"),
("M0041","台塑新智能科技股份有限公司","investee","completed_or_decided","台塑新智能科技股份有限公司；與公司關係：本公司持有25%股權之轉投資公司"),
("M0059","富邦智能運算股份有限公司","investee","completed_or_decided","富邦智能運算股份有限公司；與公司之關係：無。"),
("M0077","強盛染整股份有限公司","divested","completed_or_decided","強盛染整股份有限公司之普通股股票"),
("M0077","新光紡織股份有限公司","share_buyer","completed_or_decided","交易相對人：新光紡織股份有限公司其與公司之關係：本公司之關係人"),
("M0095","眾意能源股份有限公司","investee","completed_or_decided","眾意能源股份有限公司為本公司之其他關係人"),
("M0113","裕國冷凍冷藏股份有限公司","acquirer_of","completed_or_decided","被收購有價證券之公開發行公司名稱:裕國冷凍冷藏股份有限公司"),
("M0131","東正投資顧問股份有限公司","litigation_counterparty","completed_or_decided","本公司與東正投資顧問股份有限公司之租賃糾紛訴訟經法院調解成立。"),
("M0149","世豐螺絲股份有限公司","acquired_by","proposed","本公司接獲世豐螺絲股份有限公司申報及公告之公開收購申報書"),
("M0167","豪展醫療科技股份有限公司","acquirer_of","completed_or_decided","本公司董事會決議通過公開收購豪展醫療科技股份有限公司普通股"),
("M0203","Noda RF Technologies Co., Ltd","investee","completed_or_decided","本公司代子公司DEN公告取得Noda RF Technologies Co., Ltd及其子公司股權"),
("M0203","RF Plasma System Co., Ltd.","share_seller","completed_or_decided","交易相對人包含RF Plasma System Co., Ltd.及自然人"),
("M0221","Joyspeed Global Cargo (China) Limited","investee","completed_or_decided","代子公司Jusda International Limited公告取得Joyspeed Global Cargo (China) Limited股份"),
("M0221","Wu’s Limited","share_seller","completed_or_decided","Wu’s Limited；無"),
("M0239","Foxteq Holdings Inc","share_seller","completed_or_decided","Foxteq Holdings Inc；關聯公司"),
("M0257","阿爾特汽車技術股份有限公司","investee","completed_or_decided","代子公司富鼎電子科技(嘉善)有限公司公告董事會決議通過取得阿爾特汽車技術股份有限公司股份"),
("M0257","阿爾特(青島)汽車技術諮詢有限公司","share_seller","completed_or_decided","阿爾特(青島)汽車技術諮詢有限公司及四名自然人股東；無"),
("M0275","芝浦電子(Shibaura Electronics Co., Ltd)","acquirer_of","proposed","被收購公司: 芝浦電子(Shibaura Electronics Co., Ltd)"),
("M0293","OpenAI Group PBC","investee","proposed","代子公司TSMC Partners, Ltd.公告擬投資OpenAI Group PBC"),
("M0311","力碁科技服務股份有限公司","investee","completed_or_decided","本公司董事會通過投資力碁科技服務股份有限公司特別股"),
("M0329","英華達(西安)通信科技有限公司","divested","completed_or_decided","英華達(西安)通信科技有限公司100%股權"),
("M0329","內蒙古泰昊實業有限公司","share_buyer","completed_or_decided","內蒙古泰昊實業有限公司或其關聯方"),
("M0347","華映科技（集團）股份有限公司","litigation_counterparty","proposed","公告本公司與華映科技（集團）股份有限公司間業績補償款訴訟案之協商和解事宜"),
("M0365","補丁科技股份有限公司","investee","completed_or_decided","公告本公司董事會決議投資補丁科技股份有限公司普通股"),
("M0383","陞達科技股份有限公司","merger_party","proposed","被收購公司：陞達科技股份有限公司（以下簡稱「陞達科技」）"),
("M0401","奕力科技股份有限公司","litigation_counterparty","unknown","義隆電子對奕力科技股份有限公司及碩望科技股份有限公司提起專利侵權訴訟並調整訴訟策略"),
("M0401","碩望科技股份有限公司","litigation_counterparty","unknown","義隆電子對奕力科技股份有限公司及碩望科技股份有限公司提起專利侵權訴訟並調整訴訟策略"),
("M0419","Siegfried Asset Management Limited","share_buyer","proposed","(A)交易相對人：Siegfried Asset Management Limited (B)與公司之關係：非關係人"),
("M0455","KMU LNG Shipping Pte.Ltd.","investee","completed_or_decided","代子公司Oceanic LNG Investment Pte.Ltd.公告取得新設立KMU LNG Shipping Pte.Ltd.股權"),
("M0473","長榮航勤(股)公司","investee","completed_or_decided","長榮航勤(股)公司股權長榮空廚(股)公司股權長榮空運倉儲(股)公司股權"),
("M0473","長榮空廚(股)公司","investee","completed_or_decided","長榮航勤(股)公司股權長榮空廚(股)公司股權長榮空運倉儲(股)公司股權"),
("M0473","長榮空運倉儲(股)公司","investee","completed_or_decided","長榮航勤(股)公司股權長榮空廚(股)公司股權長榮空運倉儲(股)公司股權"),
("M0473","長榮國際(股)公司","share_seller","completed_or_decided","長榮國際(股)公司，為本公司之關係人。"),
("M0491","Freshtea Japan株式會社","investee","proposed","更正代子公司展欣企業控股有限公司公告董事會決議取得Freshtea Japan株式會社 60%股權"),
("M0491","京王電鐵株式會社","share_seller","proposed","交易相對人：京王電鐵株式會社與公司之關係：原Freshtea Japan株式會社最大股東"),
("M0509","南港國際二股份有限公司","investee","completed_or_decided","本公司董事會決議增資南港國際二股份有限公司"),
("M0527","Space Exploration Technologies Corp.","investee","proposed","富邦金代人壽公告擬參與Space Exploration Technologies Corp.於美國Nasdaq掛牌之普通股初次公開發行"),
("M0545","國喬石油化學股份有限公司","investee","completed_or_decided","代子公司凱基證券公告董事會決議參與國喬石油化學股份有限公司現金增資案"),
("M0563","台北金融大樓股份有限公司","investee","proposed","台北金融大樓股份有限公司普通股"),
("M0563","台灣伊藤忠投資股份有限公司","share_seller","proposed","交易相對人：台灣伊藤忠投資股份有限公司及西松台灣投資股份有限公司；非關係人"),
("M0563","西松台灣投資股份有限公司","share_seller","proposed","交易相對人：台灣伊藤忠投資股份有限公司及西松台灣投資股份有限公司；非關係人"),
("M0599","台北金融大樓(股)公司","investee","proposed","代子公司第一銀行公告董事會決議通過認購台北金融大樓(股)公司普通股"),
("M0599","台灣伊藤忠投資股份有限公司","share_seller","proposed","(1)交易相對人：台灣伊藤忠投資股份有限公司(2)與公司之關係：無"),
("M0617","深圳寶興電線電纜製造有限公司","investee","completed_or_decided","代子公司深圳興奇宏取得深圳寶興電線電纜製造有限公司投資案"),
("M0617","深圳江銅南方有限公司","share_seller","completed_or_decided","深圳江銅南方有限公司、大悅城控股集團股份有限公司、香港華高置業有限公司(2)與公司之關係：無"),
("M0617","大悅城控股集團股份有限公司","share_seller","completed_or_decided","深圳江銅南方有限公司、大悅城控股集團股份有限公司、香港華高置業有限公司(2)與公司之關係：無"),
("M0617","香港華高置業有限公司","share_seller","completed_or_decided","深圳江銅南方有限公司、大悅城控股集團股份有限公司、香港華高置業有限公司(2)與公司之關係：無"),
("M0635","Future Electronics Inc.","investee","completed_or_decided","本公司及子公司茂宣取得Future Electronics Inc.全部股份"),
("M0635","Alonim Investments Inc.","share_seller","completed_or_decided","交易相對人：Alonim Investments Inc.與公司之關係：非本公司之關係人"),
("M0653","遠傳電信股份有限公司","litigation_counterparty","completed_or_decided","遠傳電信股份有限公司(下稱遠傳)"),
("M0689","昆山錦承電子有限公司","divested","completed_or_decided","昆山錦承電子有限公司及其子公司昆山茂科奈米陶瓷有限公司100%股權"),
("M0689","昆山茂科奈米陶瓷有限公司","divested","completed_or_decided","昆山錦承電子有限公司及其子公司昆山茂科奈米陶瓷有限公司100%股權"),
("M0689","枞弘机械(昆山)有限公司","share_buyer","completed_or_decided","枞弘机械(昆山)有限公司(非關係人)"),
("M0707","4DIVINITY PTE. LTD","investee","completed_or_decided","公告本公司董事會決議投資4DIVINITY PTE. LTD普通股"),
("M0725","萬年清公司","acquirer_of","completed_or_decided","公告董事會決議公開收購萬年清公司普通股股份"),
("M0743","誠屏科技股份有限公司","investee","completed_or_decided","標的物之名稱：誠屏科技股份有限公司標的物之性質：普通股"),
("M0743","中強光電股份有限公司","share_seller","completed_or_decided","交易相對人：(1)中強光電股份有限公司 (2)誠屏科技股份有限公司自然人股東與公司之關係：非屬關係人"),
("M0779","為升電裝工業股份有限公司","litigation_counterparty","unknown","原告:為升電裝工業股份有限公司被告:智易科技股份有限公司"),
("M0797","ClimAA Carbon, LLC","acquirer_of","completed_or_decided","代子公司Amplifi Technologies Inc.公告收購ClimAA Carbon, LLC"),
("M0797","adidas Ventures B.V.","share_seller","completed_or_decided","adidas Ventures B.V.5.交易相對人為關係人:否"),
("M0815","衡國企業(股)公司","investee","completed_or_decided","代子公司-品佳(股)公司公告董事會決議取得衡國企業(股)公司普通股"),
("M0833","晶成半導體股份有限公司","investee","completed_or_decided","代子公司晶元光電(股)公司公告取得晶成半導體股份有限公司股權"),
("M0833","英屬蓋曼群島商環宇通訊半導體控股股份有限公司","share_seller","completed_or_decided","交易相對人：英屬蓋曼群島商環宇通訊半導體控股股份有限公司(下稱：環宇-KY)與公司之關係：本公司之關係人"),
("M0851","鼎祐健康事業股份有限公司","acquired_by","proposed","本公司對鼎祐健康事業股份有限公司與臺北作想股份有限公司公開收購本公司普通股股份之相關事宜說明"),
("M0851","臺北作想股份有限公司","acquired_by","proposed","本公司對鼎祐健康事業股份有限公司與臺北作想股份有限公司公開收購本公司普通股股份之相關事宜說明"),
("M0869","祥翊製藥股份有限公司","investee","proposed","公告本公司認購祥翊製藥股份有限公司私募普通股"),
("M0887","恆伸股份有限公司","litigation_counterparty","unknown","相對人：恆伸股份有限公司"),
("M0905","富騰國際實業股份有限公司","investee","completed_or_decided","富騰國際實業股份有限公司；非本公司關係人"),
("M0923","廣東省第二人民醫院","litigation_counterparty","completed_or_decided","原告/被告：廣東省第二人民醫院原告/被告：合富（中國）醫療科技股份有限公司"),
("M0941","台鋼能源股份有限公司","investee","completed_or_decided","公告決議取得台鋼能源股份有限公司100%股權"),
("M0941","久陽精密股份有限公司","share_seller","completed_or_decided","交易相對人:久陽精密股份有限公司與公司之關係:其他關係人"),
("M0959","開酷科技股份有限公司","merger_party","proposed","公告本公司董事會決議以股份轉換方式取得開酷科技股份有限公司百分之百股份"),
("M0995","遠傳電信股份有限公司系統整合分公司","litigation_counterparty","completed_or_decided","法律事件之當事人:遠傳電信股份有限公司系統整合分公司"),
("M1013","詠昇電子公司","acquirer_of","completed_or_decided","公告董事會決議公開收購詠昇電子公司普通股股份"),
("M1031","Phoenix Place Holdings Limited","share_seller","completed_or_decided","向「捷邦國際科技股份有限公司」100%子公司Phoenix Place Holdings Limited購買"),
("M1049","鑽全實業股份有限公司","investee","proposed","公告本公司董事會決議認購鑽全實業股份有限公司私募普通股"),
("M1085","GOLDEN AVENUE GROUP LIMITED","divested","proposed","本公司持股100%之子公司GOLDEN AVENUE GROUP LIMITED全數股權"),
("M1085","歡動(香港)科技有限公司","share_buyer","proposed","(1)交易相對人：歡動(香港)科技有限公司(2)與公司之關係：無"),
("M1103","國巨股份有限公司","acquired_by","proposed","本公司對國巨股份有限公司公開收購本公司普通股股份之相關事宜說明"),
("M1121","全球數位媒體股份有限公司","litigation_counterparty","completed_or_decided","代子公司台灣數位寬頻有線電視(股)公司公告就與全球數位媒體股份有限公司106至109年11月頻道授權費用爭議之訴訟結果說明"),
("M1139","台信電訊股份有限公司","acquired_by","proposed","本公司接獲台信電訊股份有限公司申報及公告之公開收購申報書"),
("M1175","英諾賽科（蘇州）科技股份有限公司","investee","proposed","本公司擬投資英諾賽科（蘇州）科技股份有限公司"),
("M1193","AOP Orphan Pharmaceuticals GmbH","litigation_counterparty","unknown","相對人：AOP Orphan Pharmaceuticals GmbH（簡稱AOP）"),
("M1211","泰福生技股份有限公司","merger_party","proposed","存續公司：泰福生技股份有限公司(以下簡稱「泰福生技」)"),
("M1229","先進光電科技股份有限公司","litigation_counterparty","unknown","原告：先進光電科技股份有限公司被告：久禾光電股份有限公司、王世岳先生"),
("M1247","歐瑞生物科技股份有限公司","contract_counterparty","terminated","契約或承諾相對人:歐瑞生物科技股份有限公司"),
("M1265","斐成開發科技股份有限公司","acquired_by","proposed","本公司對斐成開發科技股份有限公司與世紀民生科技股份有限公司公開收購本公司普通股股份之審議委員會結果"),
("M1265","世紀民生科技股份有限公司","acquired_by","proposed","本公司對斐成開發科技股份有限公司與世紀民生科技股份有限公司公開收購本公司普通股股份之審議委員會結果"),
("M1283","欣普羅光電股份有限公司","investee","proposed","公告本公司董事會決議認購欣普羅光電股份有限公司私募普通股"),
("M1301","臺北大眾捷運股份有限公司","contract_counterparty","terminated","契約或承諾相對人:臺北大眾捷運股份有限公司"),
("M1319","資廚管理顧問股份有限公司","acquirer_of","completed_or_decided","公告本公司董事會決議通過重要子公司九易宇軒股份有限公司收購資廚管理顧問股份有限公司"),
("M1319","iCHEF CO., LTD.","share_seller","completed_or_decided","iCHEF CO., LTD.5.交易相對人為關係人:否"),
("M1355","兆洋(股)公司","investee","completed_or_decided","公告本公司董事會決議透過子公司台福宜號能源(股)公司取得兆洋(股)公司之股權案"),
("M1355","GRP II Taiwan UK Limited","share_seller","completed_or_decided","英商GRP II Taiwan UK Limited，非關係人"),
("M1373","弋果文化事業股份有限公司","acquired_by","proposed","本公司對弋果文化事業股份有限公司公開收購本公司普通股股份之相關事宜說明"),
("M1391","義隆電子股份有限公司","litigation_counterparty","completed_or_decided","公告義隆電子股份有限公司對本公司之重要子公司奕力科技股份有限公司提起專利侵權訴訟之一審判決結果"),
("M1409","酈天永續科技股份有限公司","investee","completed_or_decided","公告本公司董事會決議投資酈天永續科技股份有限公司"),
("M1427","江蘇美事科電機製造有限公司","investee","completed_or_decided","代子公司新代科技(蘇州)有限公司公告投資江蘇美事科電機製造有限公司"),
("M1445","開泰股份有限公司","investee","proposed","標的物之名稱：開泰股份有限公司標的物之性質：普通股"),
("M1463","東元電機股份有限公司","merger_party","proposed","本公司與東元電機股份有限公司(以下簡稱「東元電機」)於113年4月10日分別經各自董事會同意"),
("M1481","藍新科技股份有限公司","divested","completed_or_decided","藍新科技股份有限公司普通股"),
("M1481","福臨投資有限公司","share_buyer","completed_or_decided","交易相對人:福臨投資有限公司自然人共39位與公司之關係:均非為關係人"),
("M1499","瀚泰能源股份有限公司","investee","proposed","瀚泰能源股份有限公司(以下簡稱：瀚泰)普通股股權"),
("M1499","永泰企業股份有限公司","share_seller","proposed","交易相對人:永泰企業股份有限公司與本公司關係:無"),
("M1517","神馬實業股份有限公司","litigation_counterparty","completed_or_decided","上訴人（一審原告）：神馬實業股份有限公司被上訴人（一審被告）：建新國際股份有限公司"),
("M1535","德欣先進股份有限公司","investee","proposed","補充公告本公司購買德欣先進股份有限公司股權事宜"),
]
SELLERS = "(1)交易相對人：義惜投資股份有限公司、毓森投資企業有限公司、建霖投資股份有限公司、勇逸投資有限公司、銘億投資開發有限公司、美信投資股份有限公司、福祿壽國際酒品股份有限公司、承龍投資有限公司(2)交易相對人與公司之關係：非為本公司之關係人"
for n in ["義惜投資股份有限公司","毓森投資企業有限公司","建霖投資股份有限公司","勇逸投資有限公司","銘億投資開發有限公司","美信投資股份有限公司","福祿壽國際酒品股份有限公司","承龍投資有限公司"]:
    R.append(("M1535", n, "share_seller", "proposed", SELLERS))
R += [
("M1553","久裕國際投資股份有限公司","acquired_by","proposed","本公司對久裕國際投資股份有限公司公開收購本公司普通股股份之相關事宜說明"),
("M1589","潤泰精密材料(股)公司","contract_counterparty","completed_or_decided","契約相對人及其與公司之關係:潤泰精密材料(股)公司、其他關係人"),
]

# load inputs
recs = {}
for line in open(IN, encoding="utf-8"):
    line = line.strip()
    if line:
        o = json.loads(line)
        recs[o["id"]] = o

rows, seen, errors = [], set(), []
for (rid, target, rel, status, quote) in R:
    rec = recs.get(rid)
    if rec is None:
        errors.append(("no record", rid)); continue
    hay = [rec["title"], rec["text"]]
    if not any(quote in h for h in hay):
        errors.append(("quote not substring", rid, target, quote[:40])); continue
    if target not in quote:
        errors.append(("target not in quote", rid, target)); continue
    if len(quote) > 200:
        errors.append(("quote too long", rid, target)); continue
    key = (rid, target, rel)
    if key in seen:
        errors.append(("dup", rid, target, rel)); continue
    seen.add(key)
    rows.append({"id": rid, "target": target, "relation": rel, "status": status, "quote": quote})

if errors:
    for e in errors: print("FAIL", e)
    sys.exit(1)

with open(OUT, "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

with_rows = {r["id"] for r in rows}
zero = sorted(k for k in recs if k not in with_rows)
print("input records:", len(recs))
print("rows written:", len(rows))
print("records with zero rows:", len(zero), zero)
